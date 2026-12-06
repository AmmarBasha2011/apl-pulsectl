"""مولّد تلقائياً — مكتبة pulsectl لـ APL.

مكتبة pulsectl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pulsectl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PULSECTL_FUNCS = {
    "بولسيكتل_بولسيكتل_اسيرت_بولس_وبجيكت": "pulsectl.pulsectl.assert_pulse_object",
    "بولسيكتل_بولسيكتل_بولس": "pulsectl.pulsectl.Pulse",
    "بولسيكتل_بولسيكتل_بولس_أغلق": "pulsectl.pulsectl.Pulse.close",
    "بولسيكتل_بولسيكتل_بولس_افتراضي_ضبط": "pulsectl.pulsectl.Pulse.default_set",
    "بولسيكتل_بولسيكتل_بولس_بلي_عينة": "pulsectl.pulsectl.Pulse.play_sample",
    "بولسيكتل_بولسيكتل_بولس_بورت_ضبط": "pulsectl.pulsectl.Pulse.port_set",
    "بولسيكتل_بولسيكتل_بولس_بورت_معلومات": "pulsectl.pulsectl.PulsePortInfo",
    "بولسيكتل_بولسيكتل_بولس_تدفق_ريستور_احذف": "pulsectl.pulsectl.Pulse.stream_restore_delete",
    "بولسيكتل_بولسيكتل_بولس_تدفق_ريستور_اقرأ": "pulsectl.pulsectl.Pulse.stream_restore_read",
    "بولسيكتل_بولسيكتل_بولس_تدفق_ريستور_اكتب": "pulsectl.pulsectl.Pulse.stream_restore_write",
    "بولسيكتل_بولسيكتل_بولس_تدفق_ريستور_تيست": "pulsectl.pulsectl.Pulse.stream_restore_test",
    "بولسيكتل_بولسيكتل_بولس_تدفق_ريستور_قائمة": "pulsectl.pulsectl.Pulse.stream_restore_list",
    "بولسيكتل_بولسيكتل_بولس_جلب_بيك_عينة": "pulsectl.pulsectl.Pulse.get_peak_sample",
    "بولسيكتل_بولسيكتل_بولس_جلب_ساورك_حسب_اسم": "pulsectl.pulsectl.Pulse.get_source_by_name",
    "بولسيكتل_بولسيكتل_بولس_جلب_سينك_حسب_اسم": "pulsectl.pulsectl.Pulse.get_sink_by_name",
    "بولسيكتل_بولسيكتل_بولس_جلب_كارد_حسب_اسم": "pulsectl.pulsectl.Pulse.get_card_by_name",
    "بولسيكتل_بولسيكتل_بولس_خطأ": "pulsectl.pulsectl.PulseError",
    "بولسيكتل_بولسيكتل_بولس_ديسكونيكت": "pulsectl.pulsectl.Pulse.disconnect",
    "بولسيكتل_بولسيكتل_بولس_ديسكونيكتيد": "pulsectl.pulsectl.PulseDisconnected",
    "بولسيكتل_بولسيكتل_بولس_ساورك_افتراضي_جلب": "pulsectl.pulsectl.Pulse.source_default_get",
    "بولسيكتل_بولسيكتل_بولس_ساورك_افتراضي_ضبط": "pulsectl.pulsectl.Pulse.source_default_set",
    "بولسيكتل_بولسيكتل_بولس_ساورك_اوتبوت_فولوم_ضبط": "pulsectl.pulsectl.Pulse.source_output_volume_set",
    "بولسيكتل_بولسيكتل_بولس_ساورك_اوتبوت_قائمة": "pulsectl.pulsectl.Pulse.source_output_list",
    "بولسيكتل_بولسيكتل_بولس_ساورك_اوتبوت_معلومات": "pulsectl.pulsectl.Pulse.source_output_info",
    "بولسيكتل_بولسيكتل_بولس_ساورك_اوتبوت_معلومات_2": "pulsectl.pulsectl.PulseSourceOutputInfo",
    "بولسيكتل_بولسيكتل_بولس_ساورك_اوتبوت_موت": "pulsectl.pulsectl.Pulse.source_output_mute",
    "بولسيكتل_بولسيكتل_بولس_ساورك_اوتبوت_موف": "pulsectl.pulsectl.Pulse.source_output_move",
    "بولسيكتل_بولسيكتل_بولس_ساورك_بورت_ضبط": "pulsectl.pulsectl.Pulse.source_port_set",
    "بولسيكتل_بولسيكتل_بولس_ساورك_سوسبيند": "pulsectl.pulsectl.Pulse.source_suspend",
    "بولسيكتل_بولسيكتل_بولس_ساورك_فولوم_ضبط": "pulsectl.pulsectl.Pulse.source_volume_set",
    "بولسيكتل_بولسيكتل_بولس_ساورك_قائمة": "pulsectl.pulsectl.Pulse.source_list",
    "بولسيكتل_بولسيكتل_بولس_ساورك_معلومات": "pulsectl.pulsectl.Pulse.source_info",
    "بولسيكتل_بولسيكتل_بولس_ساورك_معلومات_2": "pulsectl.pulsectl.PulseSourceInfo",
    "بولسيكتل_بولسيكتل_بولس_ساورك_موت": "pulsectl.pulsectl.Pulse.source_mute",
    "بولسيكتل_بولسيكتل_بولس_سيرفير_معلومات": "pulsectl.pulsectl.Pulse.server_info",
    "بولسيكتل_بولسيكتل_بولس_سيرفير_معلومات_2": "pulsectl.pulsectl.PulseServerInfo",
    "بولسيكتل_بولسيكتل_بولس_سينك_افتراضي_جلب": "pulsectl.pulsectl.Pulse.sink_default_get",
    "بولسيكتل_بولسيكتل_بولس_سينك_افتراضي_ضبط": "pulsectl.pulsectl.Pulse.sink_default_set",
    "بولسيكتل_بولسيكتل_بولس_سينك_بورت_ضبط": "pulsectl.pulsectl.Pulse.sink_port_set",
    "بولسيكتل_بولسيكتل_بولس_سينك_سوسبيند": "pulsectl.pulsectl.Pulse.sink_suspend",
    "بولسيكتل_بولسيكتل_بولس_سينك_فولوم_ضبط": "pulsectl.pulsectl.Pulse.sink_volume_set",
    "بولسيكتل_بولسيكتل_بولس_سينك_قائمة": "pulsectl.pulsectl.Pulse.sink_list",
    "بولسيكتل_بولسيكتل_بولس_سينك_معلومات": "pulsectl.pulsectl.Pulse.sink_info",
    "بولسيكتل_بولسيكتل_بولس_سينك_معلومات_2": "pulsectl.pulsectl.PulseSinkInfo",
    "بولسيكتل_بولسيكتل_بولس_سينك_موت": "pulsectl.pulsectl.Pulse.sink_mute",
    "بولسيكتل_بولسيكتل_بولس_سينك_ينبوت_فولوم_ضبط": "pulsectl.pulsectl.Pulse.sink_input_volume_set",
    "بولسيكتل_بولسيكتل_بولس_سينك_ينبوت_قائمة": "pulsectl.pulsectl.Pulse.sink_input_list",
    "بولسيكتل_بولسيكتل_بولس_سينك_ينبوت_معلومات": "pulsectl.pulsectl.Pulse.sink_input_info",
    "بولسيكتل_بولسيكتل_بولس_سينك_ينبوت_معلومات_2": "pulsectl.pulsectl.PulseSinkInputInfo",
    "بولسيكتل_بولسيكتل_بولس_سينك_ينبوت_موت": "pulsectl.pulsectl.Pulse.sink_input_mute",
    "بولسيكتل_بولسيكتل_بولس_سينك_ينبوت_موف": "pulsectl.pulsectl.Pulse.sink_input_move",
    "بولسيكتل_بولسيكتل_بولس_ضبط_بول_فونك": "pulsectl.pulsectl.Pulse.set_poll_func",
    "بولسيكتل_بولسيكتل_بولس_فهرس_خطأ": "pulsectl.pulsectl.PulseIndexError",
    "بولسيكتل_بولسيكتل_بولس_فولوم_تشانج_كل_تشانس": "pulsectl.pulsectl.Pulse.volume_change_all_chans",
    "بولسيكتل_بولسيكتل_بولس_فولوم_جلب_كل_تشانس": "pulsectl.pulsectl.Pulse.volume_get_all_chans",
    "بولسيكتل_بولسيكتل_بولس_فولوم_ضبط": "pulsectl.pulsectl.Pulse.volume_set",
    "بولسيكتل_بولسيكتل_بولس_فولوم_ضبط_كل_تشانس": "pulsectl.pulsectl.Pulse.volume_set_all_chans",
    "بولسيكتل_بولسيكتل_بولس_فولوم_معلومات": "pulsectl.pulsectl.PulseVolumeInfo",
    "بولسيكتل_بولسيكتل_بولس_فولوم_معلومات_إلى_ستروكت": "pulsectl.pulsectl.PulseVolumeInfo.to_struct",
    "بولسيكتل_بولسيكتل_بولس_كارد_بروفيل_ضبط": "pulsectl.pulsectl.Pulse.card_profile_set",
    "بولسيكتل_بولسيكتل_بولس_كارد_بروفيل_ضبط_حسب_فهرس": "pulsectl.pulsectl.Pulse.card_profile_set_by_index",
    "بولسيكتل_بولسيكتل_بولس_كارد_بروفيل_معلومات": "pulsectl.pulsectl.PulseCardProfileInfo",
    "بولسيكتل_بولسيكتل_بولس_كارد_بورت_معلومات": "pulsectl.pulsectl.PulseCardPortInfo",
    "بولسيكتل_بولسيكتل_بولس_كارد_قائمة": "pulsectl.pulsectl.Pulse.card_list",
    "بولسيكتل_بولسيكتل_بولس_كارد_معلومات": "pulsectl.pulsectl.Pulse.card_info",
    "بولسيكتل_بولسيكتل_بولس_كارد_معلومات_2": "pulsectl.pulsectl.PulseCardInfo",
    "بولسيكتل_بولسيكتل_بولس_كلينت_قائمة": "pulsectl.pulsectl.Pulse.client_list",
    "بولسيكتل_بولسيكتل_بولس_كلينت_معلومات": "pulsectl.pulsectl.Pulse.client_info",
    "بولسيكتل_بولسيكتل_بولس_كلينت_معلومات_2": "pulsectl.pulsectl.PulseClientInfo",
    "بولسيكتل_بولسيكتل_بولس_كونيكت": "pulsectl.pulsectl.Pulse.connect",
    "بولسيكتل_بولسيكتل_بولس_لوب_إيقاف": "pulsectl.pulsectl.PulseLoopStop",
    "بولسيكتل_بولسيكتل_بولس_موت": "pulsectl.pulsectl.Pulse.mute",
    "بولسيكتل_بولسيكتل_بولس_مودول_حمّل": "pulsectl.pulsectl.Pulse.module_load",
    "بولسيكتل_بولسيكتل_بولس_مودول_قائمة": "pulsectl.pulsectl.Pulse.module_list",
    "بولسيكتل_بولسيكتل_بولس_مودول_معلومات": "pulsectl.pulsectl.Pulse.module_info",
    "بولسيكتل_بولسيكتل_بولس_مودول_معلومات_2": "pulsectl.pulsectl.PulseModuleInfo",
    "بولسيكتل_بولسيكتل_بولس_مودول_ونلود": "pulsectl.pulsectl.Pulse.module_unload",
    "بولسيكتل_بولسيكتل_بولس_وبجيكت": "pulsectl.pulsectl.PulseObject",
    "بولسيكتل_بولسيكتل_بولس_وبيراتيون_فيليد": "pulsectl.pulsectl.PulseOperationFailed",
    "بولسيكتل_بولسيكتل_بولس_وبيراتيون_ينفاليد": "pulsectl.pulsectl.PulseOperationInvalid",
    "بولسيكتل_بولسيكتل_بولس_يفينت_رد_نداء_ضبط": "pulsectl.pulsectl.Pulse.event_callback_set",
    "بولسيكتل_بولسيكتل_بولس_يفينت_ليستين": "pulsectl.pulsectl.Pulse.event_listen",
    "بولسيكتل_بولسيكتل_بولس_يفينت_ليستين_إيقاف": "pulsectl.pulsectl.Pulse.event_listen_stop",
    "بولسيكتل_بولسيكتل_بولس_يفينت_ماسك_ضبط": "pulsectl.pulsectl.Pulse.event_mask_set",
    "بولسيكتل_بولسيكتل_بولس_يفينت_معلومات": "pulsectl.pulsectl.PulseEventInfo",
    "بولسيكتل_بولسيكتل_بولس_يكست_تدفق_ريستور_معلومات": "pulsectl.pulsectl.PulseExtStreamRestoreInfo",
    "بولسيكتل_بولسيكتل_بولس_يكست_تدفق_ريستور_معلومات_إلى_ستروكت": "pulsectl.pulsectl.PulseExtStreamRestoreInfo.to_struct",
    "بولسيكتل_بولسيكتل_بولس_يكست_تدفق_ريستور_معلومات_ستروكت_فروم_قيمة": "pulsectl.pulsectl.PulseExtStreamRestoreInfo.struct_from_value",
    "بولسيكتل_بولسيكتل_بولس_ينيت": "pulsectl.pulsectl.Pulse.init",
    "بولسيكتل_بولسيكتل_غلاف_ويث_سيج_معلومات": "pulsectl.pulsectl.wrapper_with_sig_info",
    "بولسيكتل_بولسيكتل_فاك_قفل": "pulsectl.pulsectl.FakeLock",
    "بولسيكتل_بولسيكتل_كونيكت_إلى_كلي": "pulsectl.pulsectl.connect_to_cli",
    "بولسيكتل_بولسيكتل_ينوم": "pulsectl.pulsectl.Enum",
    "بولسيكتل_بولسيكتل_ينوم_قيمة": "pulsectl.pulsectl.EnumValue",
    "بولسيكتل_لوكوب_بولس_وبج_لوكوب": "pulsectl.lookup.pulse_obj_lookup",
}

PULSECTL_CONSTS = {
}

IMPORT_MODULES = ['pulsectl', 'pulsectl.lookup', 'pulsectl.pulsectl']
IMPORT_CHECK = r"(?<![\w.])(?:pulsectl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PULSECTL_HELP = [
    "# pulsectl - مكتبة pulsectl للغة APL",
]

_PULSECTL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pulsectl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PULSECTL_CONSTS:
        return PULSECTL_CONSTS[word]
    if word in PULSECTL_FUNCS:
        return PULSECTL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PULSECTL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PULSECTL_TOKEN.sub(_pulsectl_replace, text)
