# مكتبة taskgroup للغة APL

مكتبة taskgroup للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `taskgroup`.

## التثبيت

```
عمار مكتبة تحميل taskgroup
```

أو من داخل مشروعك:

```apl
استورد taskgroup
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `taskgroup`، فلازم تكون متسطبة:

```
pip install taskgroup
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 25، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تاسكجراوب_تاسكجراوبس_تاسك_جمّع` | `taskgroup.taskgroups.TaskGroup` | دالة |
| `تاسكجراوب_تاسكجراوبس_تاسك_جمّع_إنشاء_تاسك` | `taskgroup.taskgroups.TaskGroup.create_task` | دالة |
| `تاسكجراوب_تاسكس_تاسك` | `taskgroup.tasks.Task` | دالة |
| `تاسكجراوب_تاسكس_تاسك_جلب_كورو` | `taskgroup.tasks.Task.get_coro` | دالة |
| `تاسكجراوب_تاسكس_تاسك_فاكتوري` | `taskgroup.tasks.task_factory` | دالة |
| `تاسكجراوب_تاسكس_تاسك_كانسيل` | `taskgroup.tasks.Task.cancel` | دالة |
| `تاسكجراوب_تاسكس_تاسك_كانسيلينج` | `taskgroup.tasks.Task.cancelling` | دالة |
| `تاسكجراوب_تاسكس_تاسك_ونكانسيل` | `taskgroup.tasks.Task.uncancel` | دالة |
| `تاسكجراوب_تيمياوتس_مهلة` | `taskgroup.timeouts.Timeout` | دالة |
| `تاسكجراوب_تيمياوتس_مهلة_2` | `taskgroup.timeouts.timeout` | دالة |
| `تاسكجراوب_تيمياوتس_مهلة_عند` | `taskgroup.timeouts.timeout_at` | دالة |
| `تاسكجراوب_رونيرس_رونير` | `taskgroup.runners.Runner` | دالة |
| `تاسكجراوب_رونيرس_رونير_أغلق` | `taskgroup.runners.Runner.close` | دالة |
| `تاسكجراوب_رونيرس_رونير_جلب_لوب` | `taskgroup.runners.Runner.get_loop` | دالة |
| `تاسكجراوب_رونيرس_رونير_شغّل` | `taskgroup.runners.Runner.run` | دالة |
| `تاسكجراوب_رونيرس_شغّل` | `taskgroup.runners.run` | دالة |
| `تاسكجراوب_ينستال_انتظار_تاسك_ريستشيدوليد` | `taskgroup.install.WaitTaskRescheduled` | دالة |
| `تاسكجراوب_ينستال_انتظار_تاسك_ريستشيدوليد_أضف_دون_رد_نداء` | `taskgroup.install.WaitTaskRescheduled.add_done_callback` | دالة |
| `تاسكجراوب_ينستال_انتظار_تاسك_ريستشيدوليد_جلب_لوب` | `taskgroup.install.WaitTaskRescheduled.get_loop` | دالة |
| `تاسكجراوب_ينستال_انتظار_تاسك_ريستشيدوليد_كانسيل` | `taskgroup.install.WaitTaskRescheduled.cancel` | دالة |
| `تاسكجراوب_ينستال_وراب_كورو` | `taskgroup.install.WrapCoro` | دالة |
| `تاسكجراوب_ينستال_وراب_كورو_أغلق` | `taskgroup.install.WrapCoro.close` | دالة |
| `تاسكجراوب_ينستال_وراب_كورو_ثرو` | `taskgroup.install.WrapCoro.throw` | دالة |
| `تاسكجراوب_ينستال_وراب_كورو_سيند` | `taskgroup.install.WrapCoro.send` | دالة |
| `تاسكجراوب_ينستال_ينستال_ونكانسيل` | `taskgroup.install.install_uncancel` | دالة |
| `تاسكجراوب_تاسكس_TYPE_تشيكينج` | `taskgroup.tasks.TYPE_CHECKING` | ثابت |
