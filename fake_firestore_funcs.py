"""مولّد تلقائياً — مكتبة fake_firestore لـ APL.

مكتبة fake_firestore للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fake_firestore، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FAKE_FIRESTORE_FUNCS = {
    "فاك_فيريستور_اسينك_ترانساكتيون_اسينك_ترانساكتيونال": "fake_firestore.async_transaction.async_transactional",
    "فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_اكتب_باتش": "fake_firestore.async_transaction.AsyncFakeWriteBatch",
    "فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_اكتب_باتش_إنشاء": "fake_firestore.async_transaction.AsyncFakeWriteBatch.create",
    "فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_اكتب_باتش_احذف": "fake_firestore.async_transaction.AsyncFakeWriteBatch.delete",
    "فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_اكتب_باتش_حدّث": "fake_firestore.async_transaction.AsyncFakeWriteBatch.update",
    "فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_اكتب_باتش_ضبط": "fake_firestore.async_transaction.AsyncFakeWriteBatch.set",
    "فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_اكتب_باتش_كوميت": "fake_firestore.async_transaction.AsyncFakeWriteBatch.commit",
    "فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_ترانساكتيون": "fake_firestore.async_transaction.AsyncFakeTransaction",
    "فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_ترانساكتيون_احذف": "fake_firestore.async_transaction.AsyncFakeTransaction.delete",
    "فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_ترانساكتيون_جلب": "fake_firestore.async_transaction.AsyncFakeTransaction.get",
    "فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_ترانساكتيون_جلب_كل": "fake_firestore.async_transaction.AsyncFakeTransaction.get_all",
    "فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_ترانساكتيون_حدّث": "fake_firestore.async_transaction.AsyncFakeTransaction.update",
    "فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_ترانساكتيون_ضبط": "fake_firestore.async_transaction.AsyncFakeTransaction.set",
    "فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_ترانساكتيون_كوميت": "fake_firestore.async_transaction.AsyncFakeTransaction.commit",
    "فاك_فيريستور_اسينك_دوكومينت_اسينك_فاك_دوكومينت_ريفيرينك": "fake_firestore.async_document.AsyncFakeDocumentReference",
    "فاك_فيريستور_اسينك_دوكومينت_اسينك_فاك_دوكومينت_ريفيرينك_إنشاء": "fake_firestore.async_document.AsyncFakeDocumentReference.create",
    "فاك_فيريستور_اسينك_دوكومينت_اسينك_فاك_دوكومينت_ريفيرينك_احذف": "fake_firestore.async_document.AsyncFakeDocumentReference.delete",
    "فاك_فيريستور_اسينك_دوكومينت_اسينك_فاك_دوكومينت_ريفيرينك_جلب": "fake_firestore.async_document.AsyncFakeDocumentReference.get",
    "فاك_فيريستور_اسينك_دوكومينت_اسينك_فاك_دوكومينت_ريفيرينك_حدّث": "fake_firestore.async_document.AsyncFakeDocumentReference.update",
    "فاك_فيريستور_اسينك_دوكومينت_اسينك_فاك_دوكومينت_ريفيرينك_ضبط": "fake_firestore.async_document.AsyncFakeDocumentReference.set",
    "فاك_فيريستور_اسينك_دوكومينت_اسينك_فاك_دوكومينت_ريفيرينك_كوليكتيون": "fake_firestore.async_document.AsyncFakeDocumentReference.collection",
    "فاك_فيريستور_اسينك_دوكومينت_اسينك_فاك_دوكومينت_ريفيرينك_كوليكتيونس": "fake_firestore.async_document.AsyncFakeDocumentReference.collections",
    "فاك_فيريستور_اسينك_كلينت_اسينك_فاك_فيريستور_كلينت": "fake_firestore.async_client.AsyncFakeFirestoreClient",
    "فاك_فيريستور_اسينك_كلينت_اسينك_فاك_فيريستور_كلينت_باتش": "fake_firestore.async_client.AsyncFakeFirestoreClient.batch",
    "فاك_فيريستور_اسينك_كلينت_اسينك_فاك_فيريستور_كلينت_ترانساكتيون": "fake_firestore.async_client.AsyncFakeFirestoreClient.transaction",
    "فاك_فيريستور_اسينك_كلينت_اسينك_فاك_فيريستور_كلينت_جلب_كل": "fake_firestore.async_client.AsyncFakeFirestoreClient.get_all",
    "فاك_فيريستور_اسينك_كلينت_اسينك_فاك_فيريستور_كلينت_دوكومينت": "fake_firestore.async_client.AsyncFakeFirestoreClient.document",
    "فاك_فيريستور_اسينك_كلينت_اسينك_فاك_فيريستور_كلينت_كوليكتيون": "fake_firestore.async_client.AsyncFakeFirestoreClient.collection",
    "فاك_فيريستور_اسينك_كلينت_اسينك_فاك_فيريستور_كلينت_كوليكتيون_جمّع": "fake_firestore.async_client.AsyncFakeFirestoreClient.collection_group",
    "فاك_فيريستور_اسينك_كلينت_اسينك_فاك_فيريستور_كلينت_كوليكتيونس": "fake_firestore.async_client.AsyncFakeFirestoreClient.collections",
    "فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك": "fake_firestore.async_collection.AsyncFakeCollectionReference",
    "فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_أضف": "fake_firestore.async_collection.AsyncFakeCollectionReference.add",
    "فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_بدء_بعد": "fake_firestore.async_collection.AsyncFakeCollectionReference.start_after",
    "فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_بدء_عند": "fake_firestore.async_collection.AsyncFakeCollectionReference.start_at",
    "فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_تدفق": "fake_firestore.async_collection.AsyncFakeCollectionReference.stream",
    "فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_حد": "fake_firestore.async_collection.AsyncFakeCollectionReference.limit",
    "فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_دوكومينت": "fake_firestore.async_collection.AsyncFakeCollectionReference.document",
    "فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_سيليكت": "fake_firestore.async_collection.AsyncFakeCollectionReference.select",
    "فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_قائمة_دوكومينتس": "fake_firestore.async_collection.AsyncFakeCollectionReference.list_documents",
    "فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_نهاية_عند": "fake_firestore.async_collection.AsyncFakeCollectionReference.end_at",
    "فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_نهاية_قبل": "fake_firestore.async_collection.AsyncFakeCollectionReference.end_before",
    "فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_وردير_حسب": "fake_firestore.async_collection.AsyncFakeCollectionReference.order_by",
    "فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_وفسيت": "fake_firestore.async_collection.AsyncFakeCollectionReference.offset",
    "فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_وهير": "fake_firestore.async_collection.AsyncFakeCollectionReference.where",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع": "fake_firestore.async_query.AsyncFakeCollectionGroup",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_بدء_بعد": "fake_firestore.async_query.AsyncFakeCollectionGroup.start_after",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_بدء_عند": "fake_firestore.async_query.AsyncFakeCollectionGroup.start_at",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_تدفق": "fake_firestore.async_query.AsyncFakeCollectionGroup.stream",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_جلب": "fake_firestore.async_query.AsyncFakeCollectionGroup.get",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_حد": "fake_firestore.async_query.AsyncFakeCollectionGroup.limit",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_سيليكت": "fake_firestore.async_query.AsyncFakeCollectionGroup.select",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_نهاية_عند": "fake_firestore.async_query.AsyncFakeCollectionGroup.end_at",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_نهاية_قبل": "fake_firestore.async_query.AsyncFakeCollectionGroup.end_before",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_وردير_حسب": "fake_firestore.async_query.AsyncFakeCollectionGroup.order_by",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_وفسيت": "fake_firestore.async_query.AsyncFakeCollectionGroup.offset",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_وهير": "fake_firestore.async_query.AsyncFakeCollectionGroup.where",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري": "fake_firestore.async_query.AsyncFakeQuery",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_بدء_بعد": "fake_firestore.async_query.AsyncFakeQuery.start_after",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_بدء_عند": "fake_firestore.async_query.AsyncFakeQuery.start_at",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_تدفق": "fake_firestore.async_query.AsyncFakeQuery.stream",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_جلب": "fake_firestore.async_query.AsyncFakeQuery.get",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_حد": "fake_firestore.async_query.AsyncFakeQuery.limit",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_سيليكت": "fake_firestore.async_query.AsyncFakeQuery.select",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_نهاية_عند": "fake_firestore.async_query.AsyncFakeQuery.end_at",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_نهاية_قبل": "fake_firestore.async_query.AsyncFakeQuery.end_before",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_وردير_حسب": "fake_firestore.async_query.AsyncFakeQuery.order_by",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_وفسيت": "fake_firestore.async_query.AsyncFakeQuery.offset",
    "فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_وهير": "fake_firestore.async_query.AsyncFakeQuery.where",
    "فاك_فيريستور_ترانساكتيون_اكتب_نتيجة": "fake_firestore.transaction.WriteResult",
    "فاك_فيريستور_ترانساكتيون_ترانساكتيونال": "fake_firestore.transaction.transactional",
    "فاك_فيريستور_ترانساكتيون_فاك_اكتب_باتش": "fake_firestore.transaction.FakeWriteBatch",
    "فاك_فيريستور_ترانساكتيون_فاك_اكتب_باتش_إنشاء": "fake_firestore.transaction.FakeWriteBatch.create",
    "فاك_فيريستور_ترانساكتيون_فاك_اكتب_باتش_احذف": "fake_firestore.transaction.FakeWriteBatch.delete",
    "فاك_فيريستور_ترانساكتيون_فاك_اكتب_باتش_حدّث": "fake_firestore.transaction.FakeWriteBatch.update",
    "فاك_فيريستور_ترانساكتيون_فاك_اكتب_باتش_ضبط": "fake_firestore.transaction.FakeWriteBatch.set",
    "فاك_فيريستور_ترانساكتيون_فاك_اكتب_باتش_كوميت": "fake_firestore.transaction.FakeWriteBatch.commit",
    "فاك_فيريستور_ترانساكتيون_فاك_ترانساكتيون": "fake_firestore.transaction.FakeTransaction",
    "فاك_فيريستور_ترانساكتيون_فاك_ترانساكتيون_إنشاء": "fake_firestore.transaction.FakeTransaction.create",
    "فاك_فيريستور_ترانساكتيون_فاك_ترانساكتيون_احذف": "fake_firestore.transaction.FakeTransaction.delete",
    "فاك_فيريستور_ترانساكتيون_فاك_ترانساكتيون_جلب": "fake_firestore.transaction.FakeTransaction.get",
    "فاك_فيريستور_ترانساكتيون_فاك_ترانساكتيون_جلب_كل": "fake_firestore.transaction.FakeTransaction.get_all",
    "فاك_فيريستور_ترانساكتيون_فاك_ترانساكتيون_حدّث": "fake_firestore.transaction.FakeTransaction.update",
    "فاك_فيريستور_ترانساكتيون_فاك_ترانساكتيون_ضبط": "fake_firestore.transaction.FakeTransaction.set",
    "فاك_فيريستور_ترانساكتيون_فاك_ترانساكتيون_كوميت": "fake_firestore.transaction.FakeTransaction.commit",
    "فاك_فيريستور_دوكومينت_فاك_دوكومينت_ريفيرينك": "fake_firestore.document.FakeDocumentReference",
    "فاك_فيريستور_دوكومينت_فاك_دوكومينت_ريفيرينك_إنشاء": "fake_firestore.document.FakeDocumentReference.create",
    "فاك_فيريستور_دوكومينت_فاك_دوكومينت_ريفيرينك_احذف": "fake_firestore.document.FakeDocumentReference.delete",
    "فاك_فيريستور_دوكومينت_فاك_دوكومينت_ريفيرينك_جلب": "fake_firestore.document.FakeDocumentReference.get",
    "فاك_فيريستور_دوكومينت_فاك_دوكومينت_ريفيرينك_حدّث": "fake_firestore.document.FakeDocumentReference.update",
    "فاك_فيريستور_دوكومينت_فاك_دوكومينت_ريفيرينك_ضبط": "fake_firestore.document.FakeDocumentReference.set",
    "فاك_فيريستور_دوكومينت_فاك_دوكومينت_ريفيرينك_كوليكتيون": "fake_firestore.document.FakeDocumentReference.collection",
    "فاك_فيريستور_دوكومينت_فاك_دوكومينت_ريفيرينك_كوليكتيونس": "fake_firestore.document.FakeDocumentReference.collections",
    "فاك_فيريستور_دوكومينت_فاك_دوكومينت_سنابشوت": "fake_firestore.document.FakeDocumentSnapshot",
    "فاك_فيريستور_دوكومينت_فاك_دوكومينت_سنابشوت_إلى_قاموس": "fake_firestore.document.FakeDocumentSnapshot.to_dict",
    "فاك_فيريستور_دوكومينت_فاك_دوكومينت_سنابشوت_جلب": "fake_firestore.document.FakeDocumentSnapshot.get",
    "فاك_فيريستور_كلينت_فاك_فيريستور_كلينت": "fake_firestore.client.FakeFirestoreClient",
    "فاك_فيريستور_كلينت_فاك_فيريستور_كلينت_باتش": "fake_firestore.client.FakeFirestoreClient.batch",
    "فاك_فيريستور_كلينت_فاك_فيريستور_كلينت_ترانساكتيون": "fake_firestore.client.FakeFirestoreClient.transaction",
    "فاك_فيريستور_كلينت_فاك_فيريستور_كلينت_جلب_كل": "fake_firestore.client.FakeFirestoreClient.get_all",
    "فاك_فيريستور_كلينت_فاك_فيريستور_كلينت_دوكومينت": "fake_firestore.client.FakeFirestoreClient.document",
    "فاك_فيريستور_كلينت_فاك_فيريستور_كلينت_ريسيت": "fake_firestore.client.FakeFirestoreClient.reset",
    "فاك_فيريستور_كلينت_فاك_فيريستور_كلينت_كوليكتيون": "fake_firestore.client.FakeFirestoreClient.collection",
    "فاك_فيريستور_كلينت_فاك_فيريستور_كلينت_كوليكتيون_جمّع": "fake_firestore.client.FakeFirestoreClient.collection_group",
    "فاك_فيريستور_كلينت_فاك_فيريستور_كلينت_كوليكتيونس": "fake_firestore.client.FakeFirestoreClient.collections",
    "فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك": "fake_firestore.collection.FakeCollectionReference",
    "فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_أضف": "fake_firestore.collection.FakeCollectionReference.add",
    "فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_بدء_بعد": "fake_firestore.collection.FakeCollectionReference.start_after",
    "فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_بدء_عند": "fake_firestore.collection.FakeCollectionReference.start_at",
    "فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_تدفق": "fake_firestore.collection.FakeCollectionReference.stream",
    "فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_جلب": "fake_firestore.collection.FakeCollectionReference.get",
    "فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_حد": "fake_firestore.collection.FakeCollectionReference.limit",
    "فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_دوكومينت": "fake_firestore.collection.FakeCollectionReference.document",
    "فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_سيليكت": "fake_firestore.collection.FakeCollectionReference.select",
    "فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_قائمة_دوكومينتس": "fake_firestore.collection.FakeCollectionReference.list_documents",
    "فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_نهاية_عند": "fake_firestore.collection.FakeCollectionReference.end_at",
    "فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_نهاية_قبل": "fake_firestore.collection.FakeCollectionReference.end_before",
    "فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_وردير_حسب": "fake_firestore.collection.FakeCollectionReference.order_by",
    "فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_وفسيت": "fake_firestore.collection.FakeCollectionReference.offset",
    "فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_وهير": "fake_firestore.collection.FakeCollectionReference.where",
    "فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع": "fake_firestore.query.FakeCollectionGroup",
    "فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_بدء_بعد": "fake_firestore.query.FakeCollectionGroup.start_after",
    "فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_بدء_عند": "fake_firestore.query.FakeCollectionGroup.start_at",
    "فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_تدفق": "fake_firestore.query.FakeCollectionGroup.stream",
    "فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_حد": "fake_firestore.query.FakeCollectionGroup.limit",
    "فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_سيليكت": "fake_firestore.query.FakeCollectionGroup.select",
    "فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_نهاية_عند": "fake_firestore.query.FakeCollectionGroup.end_at",
    "فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_نهاية_قبل": "fake_firestore.query.FakeCollectionGroup.end_before",
    "فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_وردير_حسب": "fake_firestore.query.FakeCollectionGroup.order_by",
    "فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_وفسيت": "fake_firestore.query.FakeCollectionGroup.offset",
    "فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_وهير": "fake_firestore.query.FakeCollectionGroup.where",
    "فاك_فيريستور_كويري_فاك_كويري": "fake_firestore.query.FakeQuery",
    "فاك_فيريستور_كويري_فاك_كويري_بدء_بعد": "fake_firestore.query.FakeQuery.start_after",
    "فاك_فيريستور_كويري_فاك_كويري_بدء_عند": "fake_firestore.query.FakeQuery.start_at",
    "فاك_فيريستور_كويري_فاك_كويري_تدفق": "fake_firestore.query.FakeQuery.stream",
    "فاك_فيريستور_كويري_فاك_كويري_جلب": "fake_firestore.query.FakeQuery.get",
    "فاك_فيريستور_كويري_فاك_كويري_حد": "fake_firestore.query.FakeQuery.limit",
    "فاك_فيريستور_كويري_فاك_كويري_سيليكت": "fake_firestore.query.FakeQuery.select",
    "فاك_فيريستور_كويري_فاك_كويري_نهاية_عند": "fake_firestore.query.FakeQuery.end_at",
    "فاك_فيريستور_كويري_فاك_كويري_نهاية_قبل": "fake_firestore.query.FakeQuery.end_before",
    "فاك_فيريستور_كويري_فاك_كويري_وردير_حسب": "fake_firestore.query.FakeQuery.order_by",
    "فاك_فيريستور_كويري_فاك_كويري_وفسيت": "fake_firestore.query.FakeQuery.offset",
    "فاك_فيريستور_كويري_فاك_كويري_وهير": "fake_firestore.query.FakeQuery.where",
    "فاك_فيريستور_يكسيبتيونس_الريدي_يكسيستس": "fake_firestore.exceptions.AlreadyExists",
    "فاك_فيريستور_يكسيبتيونس_كلينت_خطأ": "fake_firestore.exceptions.ClientError",
    "فاك_فيريستور_يكسيبتيونس_كونفليكت": "fake_firestore.exceptions.Conflict",
    "فاك_فيريستور_يكسيبتيونس_نوت_فاوند": "fake_firestore.exceptions.NotFound",
}

FAKE_FIRESTORE_CONSTS = {
    "فاك_فيريستور_اسينك_ترانساكتيون_TYPE_تشيكينج": "fake_firestore.async_transaction.TYPE_CHECKING",
    "فاك_فيريستور_اسينك_دوكومينت_TYPE_تشيكينج": "fake_firestore.async_document.TYPE_CHECKING",
    "فاك_فيريستور_ترانساكتيون_MAX_محاولات": "fake_firestore.transaction.MAX_ATTEMPTS",
    "فاك_فيريستور_ترانساكتيون_TYPE_تشيكينج": "fake_firestore.transaction.TYPE_CHECKING",
    "فاك_فيريستور_دوكومينت_TYPE_تشيكينج": "fake_firestore.document.TYPE_CHECKING",
    "فاك_فيريستور_كويري_TYPE_تشيكينج": "fake_firestore.query.TYPE_CHECKING",
}

IMPORT_MODULES = ['fake_firestore', 'fake_firestore.async_client', 'fake_firestore.async_collection', 'fake_firestore.async_document', 'fake_firestore.async_query', 'fake_firestore.async_transaction', 'fake_firestore.client', 'fake_firestore.collection', 'fake_firestore.document', 'fake_firestore.exceptions', 'fake_firestore.query', 'fake_firestore.transaction']
IMPORT_CHECK = r"(?<![\w.])(?:fake_firestore)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FAKE_FIRESTORE_HELP = [
    "# fake_firestore - مكتبة fake_firestore للغة APL",
]

_FAKE_FIRESTORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fake_firestore_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FAKE_FIRESTORE_CONSTS:
        return FAKE_FIRESTORE_CONSTS[word]
    if word in FAKE_FIRESTORE_FUNCS:
        return FAKE_FIRESTORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FAKE_FIRESTORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FAKE_FIRESTORE_TOKEN.sub(_fake_firestore_replace, text)
