# مكتبة gripcontrol للغة APL

مكتبة gripcontrol للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gripcontrol`.

## التثبيت

```
عمار مكتبة تحميل gripcontrol
```

أو من داخل مشروعك:

```apl
استورد gripcontrol
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gripcontrol`، فلازم تكون متسطبة:

```
pip install gripcontrol
```

## الكلمات اللي بتضيفها

**39 عنصراً عربياً** (الدوال: 39، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جريبكونترول_تشانيل_تشانيل` | `gripcontrol.channel.Channel` | دالة |
| `جريبكونترول_جريبكونترول_إنشاء_جريب_تشانيل_هيدير` | `gripcontrol.gripcontrol.create_grip_channel_header` | دالة |
| `جريبكونترول_جريبكونترول_إنشاء_هولد` | `gripcontrol.gripcontrol.create_hold` | دالة |
| `جريبكونترول_جريبكونترول_إنشاء_هولد_تدفق` | `gripcontrol.gripcontrol.create_hold_stream` | دالة |
| `جريبكونترول_جريبكونترول_إنشاء_هولد_ريسبونس` | `gripcontrol.gripcontrol.create_hold_response` | دالة |
| `جريبكونترول_جريبكونترول_بارس_جريب_وري` | `gripcontrol.gripcontrol.parse_grip_uri` | دالة |
| `جريبكونترول_جريبكونترول_ديكود_ويبسوكيت_يفينتس` | `gripcontrol.gripcontrol.decode_websocket_events` | دالة |
| `جريبكونترول_جريبكونترول_فاليدات_سيج` | `gripcontrol.gripcontrol.validate_sig` | دالة |
| `جريبكونترول_جريبكونترول_ويبسوكيت_كونترول_ميساج` | `gripcontrol.gripcontrol.websocket_control_message` | دالة |
| `جريبكونترول_جريبكونترول_ينكود_ويبسوكيت_يفينتس` | `gripcontrol.gripcontrol.encode_websocket_events` | دالة |
| `جريبكونترول_جريبوبكونترول_جريب_بوب_كونترول` | `gripcontrol.grippubcontrol.GripPubControl` | دالة |
| `جريبكونترول_جريبوبكونترول_جريب_بوب_كونترول_ابلي_جريب_إعداد` | `gripcontrol.grippubcontrol.GripPubControl.apply_grip_config` | دالة |
| `جريبكونترول_جريبوبكونترول_جريب_بوب_كونترول_بوبليش_هتب_تدفق` | `gripcontrol.grippubcontrol.GripPubControl.publish_http_stream` | دالة |
| `جريبكونترول_جريبوبكونترول_جريب_بوب_كونترول_بوبليش_هتب_ريسبونس` | `gripcontrol.grippubcontrol.GripPubControl.publish_http_response` | دالة |
| `جريبكونترول_جريبوبكونترول_جريب_بوب_كونترول_ضبط_وريجين` | `gripcontrol.grippubcontrol.GripPubControl.set_origin` | دالة |
| `جريبكونترول_ريسبونس_ريسبونس` | `gripcontrol.response.Response` | دالة |
| `جريبكونترول_هتبريسبونسيفورمات_هتب_ريسبونس_فورمات` | `gripcontrol.httpresponseformat.HttpResponseFormat` | دالة |
| `جريبكونترول_هتبريسبونسيفورمات_هتب_ريسبونس_فورمات_اسم` | `gripcontrol.httpresponseformat.HttpResponseFormat.name` | دالة |
| `جريبكونترول_هتبريسبونسيفورمات_هتب_ريسبونس_فورمات_يكسبورت` | `gripcontrol.httpresponseformat.HttpResponseFormat.export` | دالة |
| `جريبكونترول_هتبستريمفورمات_هتب_تدفق_فورمات` | `gripcontrol.httpstreamformat.HttpStreamFormat` | دالة |
| `جريبكونترول_هتبستريمفورمات_هتب_تدفق_فورمات_اسم` | `gripcontrol.httpstreamformat.HttpStreamFormat.name` | دالة |
| `جريبكونترول_هتبستريمفورمات_هتب_تدفق_فورمات_يكسبورت` | `gripcontrol.httpstreamformat.HttpStreamFormat.export` | دالة |
| `جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست` | `gripcontrol.websocketcontext.WebSocketContext` | دالة |
| `جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_أغلق` | `gripcontrol.websocketcontext.WebSocketContext.close` | دالة |
| `جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_اكسيبت` | `gripcontrol.websocketcontext.WebSocketContext.accept` | دالة |
| `جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_ديتاتش` | `gripcontrol.websocketcontext.WebSocketContext.detach` | دالة |
| `جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_ريكف` | `gripcontrol.websocketcontext.WebSocketContext.recv` | دالة |
| `جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_سوبسكريب` | `gripcontrol.websocketcontext.WebSocketContext.subscribe` | دالة |
| `جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_سيند` | `gripcontrol.websocketcontext.WebSocketContext.send` | دالة |
| `جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_سيند_بيناري` | `gripcontrol.websocketcontext.WebSocketContext.send_binary` | دالة |
| `جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_سيند_كونترول` | `gripcontrol.websocketcontext.WebSocketContext.send_control` | دالة |
| `جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_كان_ريكف` | `gripcontrol.websocketcontext.WebSocketContext.can_recv` | دالة |
| `جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_هاندل_وبكومينج_بينجس_اند_بونجس` | `gripcontrol.websocketcontext.WebSocketContext.handle_upcoming_pings_and_pongs` | دالة |
| `جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_هل_وبينينج` | `gripcontrol.websocketcontext.WebSocketContext.is_opening` | دالة |
| `جريبكونترول_ويبسوكيتكونتيكست_ويب_سوكيت_كونتيكست_ونسوبسكريب` | `gripcontrol.websocketcontext.WebSocketContext.unsubscribe` | دالة |
| `جريبكونترول_ويبسوكيتميساجيفورمات_ويب_سوكيت_ميساج_فورمات` | `gripcontrol.websocketmessageformat.WebSocketMessageFormat` | دالة |
| `جريبكونترول_ويبسوكيتميساجيفورمات_ويب_سوكيت_ميساج_فورمات_اسم` | `gripcontrol.websocketmessageformat.WebSocketMessageFormat.name` | دالة |
| `جريبكونترول_ويبسوكيتميساجيفورمات_ويب_سوكيت_ميساج_فورمات_يكسبورت` | `gripcontrol.websocketmessageformat.WebSocketMessageFormat.export` | دالة |
| `جريبكونترول_ويبسوكيتيفينت_ويب_سوكيت_يفينت` | `gripcontrol.websocketevent.WebSocketEvent` | دالة |
