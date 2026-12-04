"""مولّد تلقائياً — مكتبة taskgroup لـ APL.

مكتبة taskgroup للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية taskgroup، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TASKGROUP_FUNCS = {
    "تاسكجراوب_تاسكجراوبس_تاسك_جمّع": "taskgroup.taskgroups.TaskGroup",
    "تاسكجراوب_تاسكجراوبس_تاسك_جمّع_إنشاء_تاسك": "taskgroup.taskgroups.TaskGroup.create_task",
    "تاسكجراوب_تاسكس_تاسك": "taskgroup.tasks.Task",
    "تاسكجراوب_تاسكس_تاسك_جلب_كورو": "taskgroup.tasks.Task.get_coro",
    "تاسكجراوب_تاسكس_تاسك_فاكتوري": "taskgroup.tasks.task_factory",
    "تاسكجراوب_تاسكس_تاسك_كانسيل": "taskgroup.tasks.Task.cancel",
    "تاسكجراوب_تاسكس_تاسك_كانسيلينج": "taskgroup.tasks.Task.cancelling",
    "تاسكجراوب_تاسكس_تاسك_ونكانسيل": "taskgroup.tasks.Task.uncancel",
    "تاسكجراوب_تيمياوتس_مهلة": "taskgroup.timeouts.Timeout",
    "تاسكجراوب_تيمياوتس_مهلة_2": "taskgroup.timeouts.timeout",
    "تاسكجراوب_تيمياوتس_مهلة_عند": "taskgroup.timeouts.timeout_at",
    "تاسكجراوب_رونيرس_رونير": "taskgroup.runners.Runner",
    "تاسكجراوب_رونيرس_رونير_أغلق": "taskgroup.runners.Runner.close",
    "تاسكجراوب_رونيرس_رونير_جلب_لوب": "taskgroup.runners.Runner.get_loop",
    "تاسكجراوب_رونيرس_رونير_شغّل": "taskgroup.runners.Runner.run",
    "تاسكجراوب_رونيرس_شغّل": "taskgroup.runners.run",
    "تاسكجراوب_ينستال_انتظار_تاسك_ريستشيدوليد": "taskgroup.install.WaitTaskRescheduled",
    "تاسكجراوب_ينستال_انتظار_تاسك_ريستشيدوليد_أضف_دون_رد_نداء": "taskgroup.install.WaitTaskRescheduled.add_done_callback",
    "تاسكجراوب_ينستال_انتظار_تاسك_ريستشيدوليد_جلب_لوب": "taskgroup.install.WaitTaskRescheduled.get_loop",
    "تاسكجراوب_ينستال_انتظار_تاسك_ريستشيدوليد_كانسيل": "taskgroup.install.WaitTaskRescheduled.cancel",
    "تاسكجراوب_ينستال_وراب_كورو": "taskgroup.install.WrapCoro",
    "تاسكجراوب_ينستال_وراب_كورو_أغلق": "taskgroup.install.WrapCoro.close",
    "تاسكجراوب_ينستال_وراب_كورو_ثرو": "taskgroup.install.WrapCoro.throw",
    "تاسكجراوب_ينستال_وراب_كورو_سيند": "taskgroup.install.WrapCoro.send",
    "تاسكجراوب_ينستال_ينستال_ونكانسيل": "taskgroup.install.install_uncancel",
}

TASKGROUP_CONSTS = {
    "تاسكجراوب_تاسكس_TYPE_تشيكينج": "taskgroup.tasks.TYPE_CHECKING",
}

IMPORT_MODULES = ['taskgroup', 'taskgroup.install', 'taskgroup.runners', 'taskgroup.taskgroups', 'taskgroup.tasks', 'taskgroup.timeouts']
IMPORT_CHECK = r"(?<![\w.])(?:taskgroup)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TASKGROUP_HELP = [
    "# taskgroup - مكتبة taskgroup للغة APL",
]

_TASKGROUP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _taskgroup_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TASKGROUP_CONSTS:
        return TASKGROUP_CONSTS[word]
    if word in TASKGROUP_FUNCS:
        return TASKGROUP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TASKGROUP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TASKGROUP_TOKEN.sub(_taskgroup_replace, text)
