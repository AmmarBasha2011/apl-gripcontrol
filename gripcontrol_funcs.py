"""مولّد تلقائياً — مكتبة gripcontrol لـ APL.

مكتبة gripcontrol للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gripcontrol، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRIPCONTROL_FUNCS = {
    "جريبكونترول_تشانيل_تشانيل": "gripcontrol.channel.Channel",
    "جريبكونترول_جريبكونترول_إنشاء_جريب_تشانيل_هيدير": "gripcontrol.gripcontrol.create_grip_channel_header",
    "جريبكونترول_جريبكونترول_إنشاء_هولد": "gripcontrol.gripcontrol.create_hold",
    "جريبكونترول_جريبكونترول_إنشاء_هولد_تدفق": "gripcontrol.gripcontrol.create_hold_stream",
    "جريبكونترول_جريبكونترول_إنشاء_هولد_ريسبونس": "gripcontrol.gripcontrol.create_hold_response",
    "جريبكونترول_جريبكونترول_بارس_جريب_وري": "gripcontrol.gripcontrol.parse_grip_uri",
    "جريبكونترول_جريبكونترول_ديكود_ويبسوكيت_يفينتس": "gripcontrol.gripcontrol.decode_websocket_events",
    "جريبكونترول_جريبكونترول_فاليدات_سيج": "gripcontrol.gripcontrol.validate_sig",
    "جريبكونترول_جريبكونترول_ويبسوكيت_كونترول_ميساج": "gripcontrol.gripcontrol.websocket_control_message",
    "جريبكونترول_جريبكونترول_ينكود_ويبسوكيت_يفينتس": "gripcontrol.gripcontrol.encode_websocket_events",
    "جريبكونترول_جريبوبكونترول_جريب_بوب_كونترول": "gripcontrol.grippubcontrol.GripPubControl",
    "جريبكونترول_جريبوبكونترول_جريب_بوب_كونترول_ابلي_جريب_إعداد": "gripcontrol.grippubcontrol.GripPubControl.apply_grip_config",
    "جريبكونترول_جريبوبكونترول_جريب_بوب_كونترول_بوبليش_هتب_تدفق": "gripcontrol.grippubcontrol.GripPubControl.publish_http_stream",
    "جريبكونترول_جريبوبكونترول_جريب_بوب_كونترول_بوبليش_هتب_ريسبونس": "gripcontrol.grippubcontrol.GripPubControl.publish_http_response",
    "جريبكونترول_جريبوبكونترول_جريب_بوب_كونترول_ضبط_وريجين": "gripcontrol.grippubcontrol.GripPubControl.set_origin",
    "جريبكونترول_ريسبونس_ريسبونس": "gripcontrol.response.Response",
    "جريبكونترول_هتبريسبونسيفورمات_هتب_ريسبونس_فورمات": "gripcontrol.httpresponseformat.HttpResponseFormat",
    "جريبكونترول_هتبريسبونسيفورمات_هتب_ريسبونس_فورمات_اسم": "gripcontrol.httpresponseformat.HttpResponseFormat.name",
    "جريبكونترول_هتبريسبونسيفورمات_هتب_ريسبونس_فورمات_يكسبورت": "gripcontrol.httpresponseformat.HttpResponseFormat.export",
    "جريبكونترول_هتبستريمفورمات_هتب_تدفق_فورمات": "gripcontrol.httpstreamformat.HttpStreamFormat",
    "جريبكونترول_هتبستريمفورمات_هتب_تدفق_فورمات_اسم": "gripcontrol.httpstreamformat.HttpStreamFormat.name",
    "جريبكونترول_هتبستريمفورمات_هتب_تدفق_فورمات_يكسبورت": "gripcontrol.httpstreamformat.HttpStreamFormat.export",
    "جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست": "gripcontrol.websocketcontext.WebSocketContext",
    "جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_أغلق": "gripcontrol.websocketcontext.WebSocketContext.close",
    "جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_اكسيبت": "gripcontrol.websocketcontext.WebSocketContext.accept",
    "جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_ديتاتش": "gripcontrol.websocketcontext.WebSocketContext.detach",
    "جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_ريكف": "gripcontrol.websocketcontext.WebSocketContext.recv",
    "جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_سوبسكريب": "gripcontrol.websocketcontext.WebSocketContext.subscribe",
    "جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_سيند": "gripcontrol.websocketcontext.WebSocketContext.send",
    "جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_سيند_بيناري": "gripcontrol.websocketcontext.WebSocketContext.send_binary",
    "جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_سيند_كونترول": "gripcontrol.websocketcontext.WebSocketContext.send_control",
    "جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_كان_ريكف": "gripcontrol.websocketcontext.WebSocketContext.can_recv",
    "جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_هاندل_وبكومينج_بينجس_اند_بونجس": "gripcontrol.websocketcontext.WebSocketContext.handle_upcoming_pings_and_pongs",
    "جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_هل_وبينينج": "gripcontrol.websocketcontext.WebSocketContext.is_opening",
    "جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_ونسوبسكريب": "gripcontrol.websocketcontext.WebSocketContext.unsubscribe",
    "جريبكونترول_ويبسوكيتميساجيفورمات_ويب_سوكيت_ميساج_فورمات": "gripcontrol.websocketmessageformat.WebSocketMessageFormat",
    "جريبكونترول_ويبسوكيتميساجيفورمات_ويب_سوكيت_ميساج_فورمات_اسم": "gripcontrol.websocketmessageformat.WebSocketMessageFormat.name",
    "جريبكونترول_ويبسوكيتميساجيفورمات_ويب_سوكيت_ميساج_فورمات_يكسبورت": "gripcontrol.websocketmessageformat.WebSocketMessageFormat.export",
    "جريبكونترول_ويبسوكيتيفينت_ويب_سوكيت_يفينت": "gripcontrol.websocketevent.WebSocketEvent",
}

GRIPCONTROL_CONSTS = {
}

IMPORT_MODULES = ['gripcontrol', 'gripcontrol.channel', 'gripcontrol.gripcontrol', 'gripcontrol.grippubcontrol', 'gripcontrol.httpresponseformat', 'gripcontrol.httpstreamformat', 'gripcontrol.response', 'gripcontrol.websocketcontext', 'gripcontrol.websocketevent', 'gripcontrol.websocketmessageformat']
IMPORT_CHECK = r"(?<![\w.])(?:gripcontrol)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRIPCONTROL_HELP = [
    "# gripcontrol - مكتبة gripcontrol للغة APL",
]

_GRIPCONTROL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gripcontrol_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRIPCONTROL_CONSTS:
        return GRIPCONTROL_CONSTS[word]
    if word in GRIPCONTROL_FUNCS:
        return GRIPCONTROL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRIPCONTROL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRIPCONTROL_TOKEN.sub(_gripcontrol_replace, text)
