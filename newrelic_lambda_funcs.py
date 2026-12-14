"""مولّد تلقائياً — مكتبة newrelic_lambda لـ APL.

مكتبة newrelic_lambda للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية newrelic_lambda، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NEWRELIC_LAMBDA_FUNCS = {
    "نيوريليك_لامبدا_اجينت_بروتوكول_بروتوكول_فيناليز": "newrelic_lambda.agent_protocol.protocol_finalize",
    "نيوريليك_لامبدا_اجينت_بروتوكول_بوت_بيلود_كلاودواتش": "newrelic_lambda.agent_protocol.put_payload_cloudwatch",
    "نيوريليك_لامبدا_كلاودواتش_تسجيل_بوت_سجل_إلى_كلاودواتش": "newrelic_lambda.cloudwatch_logging.put_log_to_cloudwatch",
    "نيوريليك_لامبدا_لامبدا_هاندلير_جلب_اتريبوتيس_فور_يفينت_نوع": "newrelic_lambda.lambda_handler.get_attributes_for_event_type",
    "نيوريليك_لامبدا_لامبدا_هاندلير_ديتيكت_يفينت_نوع": "newrelic_lambda.lambda_handler.detect_event_type",
    "نيوريليك_لامبدا_لامبدا_هاندلير_لامبدا_هاندلير": "newrelic_lambda.lambda_handler.lambda_handler",
    "نيوريليك_لامبدا_لامبدا_هاندلير_لامبدا_هاندلير_غلاف": "newrelic_lambda.lambda_handler.LambdaHandlerWrapper",
    "نيوريليك_لامبدا_لامبدا_هاندلير_مسار_جلب": "newrelic_lambda.lambda_handler.path_get",
    "نيوريليك_لامبدا_لامبدا_هاندلير_مسار_طابق": "newrelic_lambda.lambda_handler.path_match",
    "نيوريليك_لامبدا_لامبدا_هاندلير_يكستراكت_يفينت_ساورك_ارن": "newrelic_lambda.lambda_handler.extract_event_source_arn",
}

NEWRELIC_LAMBDA_CONSTS = {
    "نيوريليك_لامبدا_لامبدا_هاندلير_COLD_START_ريكورديد": "newrelic_lambda.lambda_handler.COLD_START_RECORDED",
    "نيوريليك_لامبدا_لامبدا_هاندلير_ميجابيت_IN_BYTES": "newrelic_lambda.lambda_handler.MEGABYTE_IN_BYTES",
}

IMPORT_MODULES = ['newrelic_lambda', 'newrelic_lambda.agent_protocol', 'newrelic_lambda.cloudwatch_logging', 'newrelic_lambda.lambda_handler']
IMPORT_CHECK = r"(?<![\w.])(?:newrelic_lambda)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NEWRELIC_LAMBDA_HELP = [
    "# newrelic_lambda - مكتبة newrelic_lambda للغة APL",
]

_NEWRELIC_LAMBDA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _newrelic_lambda_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NEWRELIC_LAMBDA_CONSTS:
        return NEWRELIC_LAMBDA_CONSTS[word]
    if word in NEWRELIC_LAMBDA_FUNCS:
        return NEWRELIC_LAMBDA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NEWRELIC_LAMBDA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NEWRELIC_LAMBDA_TOKEN.sub(_newrelic_lambda_replace, text)
