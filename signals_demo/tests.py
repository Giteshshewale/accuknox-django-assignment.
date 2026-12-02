import threading
import time

from django.db import transaction
from django.test import TestCase, TransactionTestCase

from . import signals
from .models import Item, AuditLog


class Q1SyncOrAsync(TestCase):
    """Signals are SYNCHRONOUS: save() blocks until the handler finishes."""

    def test_signal_is_synchronous(self):
        signals.EVENTS.clear()

        signals.EVENTS.append("caller: before save")
        start = time.time()
        Item.objects.create(name="a")
        elapsed = time.time() - start
        signals.EVENTS.append("caller: after save")

        print("\nQ1 order:", signals.EVENTS, f"| save() took {elapsed:.2f}s")

        # Handler sleeps 2s. If it were async, save() would return ~instantly
        # and "caller: after save" would appear BEFORE "handler: end".
        self.assertGreaterEqual(elapsed, 2)
        self.assertEqual(signals.EVENTS, [
            "caller: before save",
            "handler: start",
            "handler: end",
            "caller: after save",
        ])


class Q2SameThread(TestCase):
    """Signals run in the SAME thread as the caller."""

    def test_signal_same_thread(self):
        caller_id = threading.get_ident()
        Item.objects.create(name="b")
        handler_id = signals.THREAD_IDS["handler"]

        print(f"\nQ2 caller thread={caller_id}, handler thread={handler_id}")
        self.assertEqual(caller_id, handler_id)


class Q3SameTransaction(TransactionTestCase):
    """Signals run in the SAME DB transaction as the caller.

    Proof: the handler inserts an AuditLog row. If the caller's transaction
    is rolled back, the handler's row disappears too -> same transaction.
    (TransactionTestCase is used so we get real commits/rollbacks, not the
    wrapping transaction that TestCase adds.)
    """

    def test_signal_same_transaction(self):
        try:
            with transaction.atomic():
                Item.objects.create(name="c")          # handler writes AuditLog
                self.assertEqual(AuditLog.objects.count(), 1)  # visible inside
                raise RuntimeError("force rollback")
        except RuntimeError:
            pass

        print("\nQ3 after rollback -> Items:", Item.objects.count(),
              "AuditLogs:", AuditLog.objects.count())
        self.assertEqual(Item.objects.count(), 0)
        # Handler's row was rolled back with the caller's -> same transaction
        self.assertEqual(AuditLog.objects.count(), 0)
