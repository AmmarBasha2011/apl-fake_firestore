Last updated: 2026-12-08

# مكتبة fake_firestore للغة APL

مكتبة fake_firestore للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fake_firestore`.

## التثبيت

```
عمار مكتبة تحميل fake_firestore
```

أو من داخل مشروعك:

```apl
استورد fake_firestore
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fake_firestore`، فلازم تكون متسطبة:

```
pip install fake-firestore
```

## الكلمات اللي بتضيفها

**152 عنصراً عربياً** (الدوال: 146، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاك_فيريستور_اسينك_ترانساكتيون_اسينك_ترانساكتيونال` | `fake_firestore.async_transaction.async_transactional` | دالة |
| `فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_اكتب_باتش` | `fake_firestore.async_transaction.AsyncFakeWriteBatch` | دالة |
| `فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_اكتب_باتش_إنشاء` | `fake_firestore.async_transaction.AsyncFakeWriteBatch.create` | دالة |
| `فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_اكتب_باتش_احذف` | `fake_firestore.async_transaction.AsyncFakeWriteBatch.delete` | دالة |
| `فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_اكتب_باتش_حدّث` | `fake_firestore.async_transaction.AsyncFakeWriteBatch.update` | دالة |
| `فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_اكتب_باتش_ضبط` | `fake_firestore.async_transaction.AsyncFakeWriteBatch.set` | دالة |
| `فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_اكتب_باتش_كوميت` | `fake_firestore.async_transaction.AsyncFakeWriteBatch.commit` | دالة |
| `فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_ترانساكتيون` | `fake_firestore.async_transaction.AsyncFakeTransaction` | دالة |
| `فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_ترانساكتيون_احذف` | `fake_firestore.async_transaction.AsyncFakeTransaction.delete` | دالة |
| `فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_ترانساكتيون_جلب` | `fake_firestore.async_transaction.AsyncFakeTransaction.get` | دالة |
| `فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_ترانساكتيون_جلب_كل` | `fake_firestore.async_transaction.AsyncFakeTransaction.get_all` | دالة |
| `فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_ترانساكتيون_حدّث` | `fake_firestore.async_transaction.AsyncFakeTransaction.update` | دالة |
| `فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_ترانساكتيون_ضبط` | `fake_firestore.async_transaction.AsyncFakeTransaction.set` | دالة |
| `فاك_فيريستور_اسينك_ترانساكتيون_اسينك_فاك_ترانساكتيون_كوميت` | `fake_firestore.async_transaction.AsyncFakeTransaction.commit` | دالة |
| `فاك_فيريستور_اسينك_دوكومينت_اسينك_فاك_دوكومينت_ريفيرينك` | `fake_firestore.async_document.AsyncFakeDocumentReference` | دالة |
| `فاك_فيريستور_اسينك_دوكومينت_اسينك_فاك_دوكومينت_ريفيرينك_إنشاء` | `fake_firestore.async_document.AsyncFakeDocumentReference.create` | دالة |
| `فاك_فيريستور_اسينك_دوكومينت_اسينك_فاك_دوكومينت_ريفيرينك_احذف` | `fake_firestore.async_document.AsyncFakeDocumentReference.delete` | دالة |
| `فاك_فيريستور_اسينك_دوكومينت_اسينك_فاك_دوكومينت_ريفيرينك_جلب` | `fake_firestore.async_document.AsyncFakeDocumentReference.get` | دالة |
| `فاك_فيريستور_اسينك_دوكومينت_اسينك_فاك_دوكومينت_ريفيرينك_حدّث` | `fake_firestore.async_document.AsyncFakeDocumentReference.update` | دالة |
| `فاك_فيريستور_اسينك_دوكومينت_اسينك_فاك_دوكومينت_ريفيرينك_ضبط` | `fake_firestore.async_document.AsyncFakeDocumentReference.set` | دالة |
| `فاك_فيريستور_اسينك_دوكومينت_اسينك_فاك_دوكومينت_ريفيرينك_كوليكتيون` | `fake_firestore.async_document.AsyncFakeDocumentReference.collection` | دالة |
| `فاك_فيريستور_اسينك_دوكومينت_اسينك_فاك_دوكومينت_ريفيرينك_كوليكتيونس` | `fake_firestore.async_document.AsyncFakeDocumentReference.collections` | دالة |
| `فاك_فيريستور_اسينك_كلينت_اسينك_فاك_فيريستور_كلينت` | `fake_firestore.async_client.AsyncFakeFirestoreClient` | دالة |
| `فاك_فيريستور_اسينك_كلينت_اسينك_فاك_فيريستور_كلينت_باتش` | `fake_firestore.async_client.AsyncFakeFirestoreClient.batch` | دالة |
| `فاك_فيريستور_اسينك_كلينت_اسينك_فاك_فيريستور_كلينت_ترانساكتيون` | `fake_firestore.async_client.AsyncFakeFirestoreClient.transaction` | دالة |
| `فاك_فيريستور_اسينك_كلينت_اسينك_فاك_فيريستور_كلينت_جلب_كل` | `fake_firestore.async_client.AsyncFakeFirestoreClient.get_all` | دالة |
| `فاك_فيريستور_اسينك_كلينت_اسينك_فاك_فيريستور_كلينت_دوكومينت` | `fake_firestore.async_client.AsyncFakeFirestoreClient.document` | دالة |
| `فاك_فيريستور_اسينك_كلينت_اسينك_فاك_فيريستور_كلينت_كوليكتيون` | `fake_firestore.async_client.AsyncFakeFirestoreClient.collection` | دالة |
| `فاك_فيريستور_اسينك_كلينت_اسينك_فاك_فيريستور_كلينت_كوليكتيون_جمّع` | `fake_firestore.async_client.AsyncFakeFirestoreClient.collection_group` | دالة |
| `فاك_فيريستور_اسينك_كلينت_اسينك_فاك_فيريستور_كلينت_كوليكتيونس` | `fake_firestore.async_client.AsyncFakeFirestoreClient.collections` | دالة |
| `فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك` | `fake_firestore.async_collection.AsyncFakeCollectionReference` | دالة |
| `فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_أضف` | `fake_firestore.async_collection.AsyncFakeCollectionReference.add` | دالة |
| `فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_بدء_بعد` | `fake_firestore.async_collection.AsyncFakeCollectionReference.start_after` | دالة |
| `فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_بدء_عند` | `fake_firestore.async_collection.AsyncFakeCollectionReference.start_at` | دالة |
| `فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_تدفق` | `fake_firestore.async_collection.AsyncFakeCollectionReference.stream` | دالة |
| `فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_حد` | `fake_firestore.async_collection.AsyncFakeCollectionReference.limit` | دالة |
| `فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_دوكومينت` | `fake_firestore.async_collection.AsyncFakeCollectionReference.document` | دالة |
| `فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_سيليكت` | `fake_firestore.async_collection.AsyncFakeCollectionReference.select` | دالة |
| `فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_قائمة_دوكومينتس` | `fake_firestore.async_collection.AsyncFakeCollectionReference.list_documents` | دالة |
| `فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_نهاية_عند` | `fake_firestore.async_collection.AsyncFakeCollectionReference.end_at` | دالة |
| `فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_نهاية_قبل` | `fake_firestore.async_collection.AsyncFakeCollectionReference.end_before` | دالة |
| `فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_وردير_حسب` | `fake_firestore.async_collection.AsyncFakeCollectionReference.order_by` | دالة |
| `فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_وفسيت` | `fake_firestore.async_collection.AsyncFakeCollectionReference.offset` | دالة |
| `فاك_فيريستور_اسينك_كوليكتيون_اسينك_فاك_كوليكتيون_ريفيرينك_وهير` | `fake_firestore.async_collection.AsyncFakeCollectionReference.where` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع` | `fake_firestore.async_query.AsyncFakeCollectionGroup` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_بدء_بعد` | `fake_firestore.async_query.AsyncFakeCollectionGroup.start_after` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_بدء_عند` | `fake_firestore.async_query.AsyncFakeCollectionGroup.start_at` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_تدفق` | `fake_firestore.async_query.AsyncFakeCollectionGroup.stream` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_جلب` | `fake_firestore.async_query.AsyncFakeCollectionGroup.get` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_حد` | `fake_firestore.async_query.AsyncFakeCollectionGroup.limit` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_سيليكت` | `fake_firestore.async_query.AsyncFakeCollectionGroup.select` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_نهاية_عند` | `fake_firestore.async_query.AsyncFakeCollectionGroup.end_at` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_نهاية_قبل` | `fake_firestore.async_query.AsyncFakeCollectionGroup.end_before` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_وردير_حسب` | `fake_firestore.async_query.AsyncFakeCollectionGroup.order_by` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_وفسيت` | `fake_firestore.async_query.AsyncFakeCollectionGroup.offset` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كوليكتيون_جمّع_وهير` | `fake_firestore.async_query.AsyncFakeCollectionGroup.where` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري` | `fake_firestore.async_query.AsyncFakeQuery` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_بدء_بعد` | `fake_firestore.async_query.AsyncFakeQuery.start_after` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_بدء_عند` | `fake_firestore.async_query.AsyncFakeQuery.start_at` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_تدفق` | `fake_firestore.async_query.AsyncFakeQuery.stream` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_جلب` | `fake_firestore.async_query.AsyncFakeQuery.get` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_حد` | `fake_firestore.async_query.AsyncFakeQuery.limit` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_سيليكت` | `fake_firestore.async_query.AsyncFakeQuery.select` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_نهاية_عند` | `fake_firestore.async_query.AsyncFakeQuery.end_at` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_نهاية_قبل` | `fake_firestore.async_query.AsyncFakeQuery.end_before` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_وردير_حسب` | `fake_firestore.async_query.AsyncFakeQuery.order_by` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_وفسيت` | `fake_firestore.async_query.AsyncFakeQuery.offset` | دالة |
| `فاك_فيريستور_اسينك_كويري_اسينك_فاك_كويري_وهير` | `fake_firestore.async_query.AsyncFakeQuery.where` | دالة |
| `فاك_فيريستور_ترانساكتيون_اكتب_نتيجة` | `fake_firestore.transaction.WriteResult` | دالة |
| `فاك_فيريستور_ترانساكتيون_ترانساكتيونال` | `fake_firestore.transaction.transactional` | دالة |
| `فاك_فيريستور_ترانساكتيون_فاك_اكتب_باتش` | `fake_firestore.transaction.FakeWriteBatch` | دالة |
| `فاك_فيريستور_ترانساكتيون_فاك_اكتب_باتش_إنشاء` | `fake_firestore.transaction.FakeWriteBatch.create` | دالة |
| `فاك_فيريستور_ترانساكتيون_فاك_اكتب_باتش_احذف` | `fake_firestore.transaction.FakeWriteBatch.delete` | دالة |
| `فاك_فيريستور_ترانساكتيون_فاك_اكتب_باتش_حدّث` | `fake_firestore.transaction.FakeWriteBatch.update` | دالة |
| `فاك_فيريستور_ترانساكتيون_فاك_اكتب_باتش_ضبط` | `fake_firestore.transaction.FakeWriteBatch.set` | دالة |
| `فاك_فيريستور_ترانساكتيون_فاك_اكتب_باتش_كوميت` | `fake_firestore.transaction.FakeWriteBatch.commit` | دالة |
| `فاك_فيريستور_ترانساكتيون_فاك_ترانساكتيون` | `fake_firestore.transaction.FakeTransaction` | دالة |
| `فاك_فيريستور_ترانساكتيون_فاك_ترانساكتيون_إنشاء` | `fake_firestore.transaction.FakeTransaction.create` | دالة |
| `فاك_فيريستور_ترانساكتيون_فاك_ترانساكتيون_احذف` | `fake_firestore.transaction.FakeTransaction.delete` | دالة |
| `فاك_فيريستور_ترانساكتيون_فاك_ترانساكتيون_جلب` | `fake_firestore.transaction.FakeTransaction.get` | دالة |
| `فاك_فيريستور_ترانساكتيون_فاك_ترانساكتيون_جلب_كل` | `fake_firestore.transaction.FakeTransaction.get_all` | دالة |
| `فاك_فيريستور_ترانساكتيون_فاك_ترانساكتيون_حدّث` | `fake_firestore.transaction.FakeTransaction.update` | دالة |
| `فاك_فيريستور_ترانساكتيون_فاك_ترانساكتيون_ضبط` | `fake_firestore.transaction.FakeTransaction.set` | دالة |
| `فاك_فيريستور_ترانساكتيون_فاك_ترانساكتيون_كوميت` | `fake_firestore.transaction.FakeTransaction.commit` | دالة |
| `فاك_فيريستور_دوكومينت_فاك_دوكومينت_ريفيرينك` | `fake_firestore.document.FakeDocumentReference` | دالة |
| `فاك_فيريستور_دوكومينت_فاك_دوكومينت_ريفيرينك_إنشاء` | `fake_firestore.document.FakeDocumentReference.create` | دالة |
| `فاك_فيريستور_دوكومينت_فاك_دوكومينت_ريفيرينك_احذف` | `fake_firestore.document.FakeDocumentReference.delete` | دالة |
| `فاك_فيريستور_دوكومينت_فاك_دوكومينت_ريفيرينك_جلب` | `fake_firestore.document.FakeDocumentReference.get` | دالة |
| `فاك_فيريستور_دوكومينت_فاك_دوكومينت_ريفيرينك_حدّث` | `fake_firestore.document.FakeDocumentReference.update` | دالة |
| `فاك_فيريستور_دوكومينت_فاك_دوكومينت_ريفيرينك_ضبط` | `fake_firestore.document.FakeDocumentReference.set` | دالة |
| `فاك_فيريستور_دوكومينت_فاك_دوكومينت_ريفيرينك_كوليكتيون` | `fake_firestore.document.FakeDocumentReference.collection` | دالة |
| `فاك_فيريستور_دوكومينت_فاك_دوكومينت_ريفيرينك_كوليكتيونس` | `fake_firestore.document.FakeDocumentReference.collections` | دالة |
| `فاك_فيريستور_دوكومينت_فاك_دوكومينت_سنابشوت` | `fake_firestore.document.FakeDocumentSnapshot` | دالة |
| `فاك_فيريستور_دوكومينت_فاك_دوكومينت_سنابشوت_إلى_قاموس` | `fake_firestore.document.FakeDocumentSnapshot.to_dict` | دالة |
| `فاك_فيريستور_دوكومينت_فاك_دوكومينت_سنابشوت_جلب` | `fake_firestore.document.FakeDocumentSnapshot.get` | دالة |
| `فاك_فيريستور_كلينت_فاك_فيريستور_كلينت` | `fake_firestore.client.FakeFirestoreClient` | دالة |
| `فاك_فيريستور_كلينت_فاك_فيريستور_كلينت_باتش` | `fake_firestore.client.FakeFirestoreClient.batch` | دالة |
| `فاك_فيريستور_كلينت_فاك_فيريستور_كلينت_ترانساكتيون` | `fake_firestore.client.FakeFirestoreClient.transaction` | دالة |
| `فاك_فيريستور_كلينت_فاك_فيريستور_كلينت_جلب_كل` | `fake_firestore.client.FakeFirestoreClient.get_all` | دالة |
| `فاك_فيريستور_كلينت_فاك_فيريستور_كلينت_دوكومينت` | `fake_firestore.client.FakeFirestoreClient.document` | دالة |
| `فاك_فيريستور_كلينت_فاك_فيريستور_كلينت_ريسيت` | `fake_firestore.client.FakeFirestoreClient.reset` | دالة |
| `فاك_فيريستور_كلينت_فاك_فيريستور_كلينت_كوليكتيون` | `fake_firestore.client.FakeFirestoreClient.collection` | دالة |
| `فاك_فيريستور_كلينت_فاك_فيريستور_كلينت_كوليكتيون_جمّع` | `fake_firestore.client.FakeFirestoreClient.collection_group` | دالة |
| `فاك_فيريستور_كلينت_فاك_فيريستور_كلينت_كوليكتيونس` | `fake_firestore.client.FakeFirestoreClient.collections` | دالة |
| `فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك` | `fake_firestore.collection.FakeCollectionReference` | دالة |
| `فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_أضف` | `fake_firestore.collection.FakeCollectionReference.add` | دالة |
| `فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_بدء_بعد` | `fake_firestore.collection.FakeCollectionReference.start_after` | دالة |
| `فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_بدء_عند` | `fake_firestore.collection.FakeCollectionReference.start_at` | دالة |
| `فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_تدفق` | `fake_firestore.collection.FakeCollectionReference.stream` | دالة |
| `فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_جلب` | `fake_firestore.collection.FakeCollectionReference.get` | دالة |
| `فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_حد` | `fake_firestore.collection.FakeCollectionReference.limit` | دالة |
| `فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_دوكومينت` | `fake_firestore.collection.FakeCollectionReference.document` | دالة |
| `فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_سيليكت` | `fake_firestore.collection.FakeCollectionReference.select` | دالة |
| `فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_قائمة_دوكومينتس` | `fake_firestore.collection.FakeCollectionReference.list_documents` | دالة |
| `فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_نهاية_عند` | `fake_firestore.collection.FakeCollectionReference.end_at` | دالة |
| `فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_نهاية_قبل` | `fake_firestore.collection.FakeCollectionReference.end_before` | دالة |
| `فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_وردير_حسب` | `fake_firestore.collection.FakeCollectionReference.order_by` | دالة |
| `فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_وفسيت` | `fake_firestore.collection.FakeCollectionReference.offset` | دالة |
| `فاك_فيريستور_كوليكتيون_فاك_كوليكتيون_ريفيرينك_وهير` | `fake_firestore.collection.FakeCollectionReference.where` | دالة |
| `فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع` | `fake_firestore.query.FakeCollectionGroup` | دالة |
| `فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_بدء_بعد` | `fake_firestore.query.FakeCollectionGroup.start_after` | دالة |
| `فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_بدء_عند` | `fake_firestore.query.FakeCollectionGroup.start_at` | دالة |
| `فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_تدفق` | `fake_firestore.query.FakeCollectionGroup.stream` | دالة |
| `فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_حد` | `fake_firestore.query.FakeCollectionGroup.limit` | دالة |
| `فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_سيليكت` | `fake_firestore.query.FakeCollectionGroup.select` | دالة |
| `فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_نهاية_عند` | `fake_firestore.query.FakeCollectionGroup.end_at` | دالة |
| `فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_نهاية_قبل` | `fake_firestore.query.FakeCollectionGroup.end_before` | دالة |
| `فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_وردير_حسب` | `fake_firestore.query.FakeCollectionGroup.order_by` | دالة |
| `فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_وفسيت` | `fake_firestore.query.FakeCollectionGroup.offset` | دالة |
| `فاك_فيريستور_كويري_فاك_كوليكتيون_جمّع_وهير` | `fake_firestore.query.FakeCollectionGroup.where` | دالة |
| `فاك_فيريستور_كويري_فاك_كويري` | `fake_firestore.query.FakeQuery` | دالة |
| `فاك_فيريستور_كويري_فاك_كويري_بدء_بعد` | `fake_firestore.query.FakeQuery.start_after` | دالة |
| `فاك_فيريستور_كويري_فاك_كويري_بدء_عند` | `fake_firestore.query.FakeQuery.start_at` | دالة |
| `فاك_فيريستور_كويري_فاك_كويري_تدفق` | `fake_firestore.query.FakeQuery.stream` | دالة |
| `فاك_فيريستور_كويري_فاك_كويري_جلب` | `fake_firestore.query.FakeQuery.get` | دالة |
| `فاك_فيريستور_كويري_فاك_كويري_حد` | `fake_firestore.query.FakeQuery.limit` | دالة |
| `فاك_فيريستور_كويري_فاك_كويري_سيليكت` | `fake_firestore.query.FakeQuery.select` | دالة |
| `فاك_فيريستور_كويري_فاك_كويري_نهاية_عند` | `fake_firestore.query.FakeQuery.end_at` | دالة |
| `فاك_فيريستور_كويري_فاك_كويري_نهاية_قبل` | `fake_firestore.query.FakeQuery.end_before` | دالة |
| `فاك_فيريستور_كويري_فاك_كويري_وردير_حسب` | `fake_firestore.query.FakeQuery.order_by` | دالة |
| `فاك_فيريستور_كويري_فاك_كويري_وفسيت` | `fake_firestore.query.FakeQuery.offset` | دالة |
| `فاك_فيريستور_كويري_فاك_كويري_وهير` | `fake_firestore.query.FakeQuery.where` | دالة |
| `فاك_فيريستور_يكسيبتيونس_الريدي_يكسيستس` | `fake_firestore.exceptions.AlreadyExists` | دالة |
| `فاك_فيريستور_يكسيبتيونس_كلينت_خطأ` | `fake_firestore.exceptions.ClientError` | دالة |
| `فاك_فيريستور_يكسيبتيونس_كونفليكت` | `fake_firestore.exceptions.Conflict` | دالة |
| `فاك_فيريستور_يكسيبتيونس_نوت_فاوند` | `fake_firestore.exceptions.NotFound` | دالة |
| `فاك_فيريستور_اسينك_ترانساكتيون_TYPE_تشيكينج` | `fake_firestore.async_transaction.TYPE_CHECKING` | ثابت |
| `فاك_فيريستور_اسينك_دوكومينت_TYPE_تشيكينج` | `fake_firestore.async_document.TYPE_CHECKING` | ثابت |
| `فاك_فيريستور_ترانساكتيون_MAX_محاولات` | `fake_firestore.transaction.MAX_ATTEMPTS` | ثابت |
| `فاك_فيريستور_ترانساكتيون_TYPE_تشيكينج` | `fake_firestore.transaction.TYPE_CHECKING` | ثابت |
| `فاك_فيريستور_دوكومينت_TYPE_تشيكينج` | `fake_firestore.document.TYPE_CHECKING` | ثابت |
| `فاك_فيريستور_كويري_TYPE_تشيكينج` | `fake_firestore.query.TYPE_CHECKING` | ثابت |
