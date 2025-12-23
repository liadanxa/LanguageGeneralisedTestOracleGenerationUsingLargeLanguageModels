import os, glob, jpype, jpype.imports

# --------- JVM + CLASSPATH SETUP ----------
BUNDLE = r"Defects4J\Lang-50b-bundle"
JVM11 = r"Java\jdk-11\bin\server\jvm.dll"  # ensure Java 11

# Locate the mis-placed helper jar (one level above jpype/__init__.py)
pkg_dir = os.path.dirname(jpype.__file__)  # ...\site-packages\jpype
site_pkgs = os.path.dirname(pkg_dir)  # ...\site-packages
helper_jar = os.path.join(site_pkgs, "org.jpype.jar")
assert os.path.exists(helper_jar), f"Missing helper jar at {helper_jar}"

# Build classpath: bundle classes + all libs + helper jar
cp = [
         os.path.join(BUNDLE, "classes"),
     ] + glob.glob(os.path.join(BUNDLE, "lib", "*.jar"))  # lib may have 0 jars
cp.append(helper_jar)
classpath = os.pathsep.join(cp)

# Start the JVM (pass JDK 11 explicitly)
if not jpype.isJVMStarted():
    jpype.startJVM(
        JVM11,
        "-ea",
        "-Duser.timezone=America/Los_Angeles",
        classpath=classpath,
        convertStrings=True,
    )

# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean
from jpype.types import JChar

# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================

# ==============================================================================

# === injected: results collector (lightweight) ======================
# This header is safe to duplicate; guards avoid redefinition.
if "__JPYPE_REFINED_COLLECTOR__" not in globals():
    __JPYPE_REFINED_COLLECTOR__ = True
    try:
        import os
        import pandas as _pd  # pandas is used if available
    except Exception:
        _pd = None

    if "RESULT_ROWS" not in globals():
        RESULT_ROWS = []  # list of dicts: {"test": ..., "expected": ..., "actual": ...}

    def __record_result__(test_id: str, expected: str, actual):
        # Keep string form of actual so Java objects won't break Excel serialization
        try:
            RESULT_ROWS.append({"test": str(test_id), "expected": str(expected), "actual": str(actual)})
        except Exception as _e:
            RESULT_ROWS.append({"test": str(test_id), "expected": str(expected), "actual": f"__record_error__: {_e}"})
        # Refresh Excel on every record; safe if file is run block-by-block
        try:
            if _pd is not None:
                _xlsx = os.path.splitext(__file__)[0] + "_results.xlsx"
                _pd.DataFrame(RESULT_ROWS).to_excel(_xlsx, index=False)
        except Exception:
            # Silently ignore if writing fails mid-run; later records will retry.
            pass
# ===================================================================
# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean
from java.io import StringWriter
from java.text import DecimalFormat
from java.text import DecimalFormatSymbols
from java.text import FieldPosition
from java.text import NumberFormat
from java.text import ParsePosition
from java.text import SimpleDateFormat
from java.time import ZoneId
from java.time import ZoneOffset
from java.util import Calendar
from java.util import Collection
from java.util import Date
from java.util import GregorianCalendar
from java.util import LinkedHashSet
from java.util import LinkedList
from java.util import List
from java.util import Locale
from java.util import SimpleTimeZone
from java.util import TimeZone
from org.apache.commons.lang.time import FastDateFormat
from java.lang import StringBuffer


# Handy aliases for casting with JObject
Object = JClass("java.lang.Object")
String = JClass("java.lang.String")
Number = JClass("java.lang.Number")
Double = JClass("java.lang.Double")
Float  = JClass("java.lang.Float")
Integer= JClass("java.lang.Integer")
Long   = JClass("java.lang.Long")
Short  = JClass("java.lang.Short")
Byte   = JClass("java.lang.Byte")
Boolean= JClass("java.lang.Boolean")
Character = JClass("java.lang.Character")
Comparable = JClass("java.lang.Comparable")

# Get private method FastDateFormat.applyRules(Calendar, StringBuffer)
applyRulesMethod = FastDateFormatClass.class_.getDeclaredMethod(
    "applyRules",
    CalendarClass.class_,
    StringBufferClass.class_,
)
applyRulesMethod.setAccessible(True)

__record_result__('testunknown', 'PASSING', '__no_mut_call_found__')
# Test 48
# --- translated method: test48 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.ITALY
mockSimpleDateFormat0 = SimpleDateFormat("", locale0)
timeZone0 = mockSimpleDateFormat0.getTimeZone()
result = oracle_getDateInstance(FastDateFormat, 0, timeZone0)
__record_result__('test48', 'PASSING', result)

# Test 62
# --- translated method: test62 ---
fastDateFormat0 = FastDateFormat.getInstance()
timeZone0 = TimeZone.getTimeZone("")
locale0 = Locale.JAPAN
result = oracle_getDateInstance(FastDateFormat, 0, timeZone0, locale0)
__record_result__('test62', 'PASSING', result)

# Test 1833
# --- translated method: test1833 ---
fastDateFormat0 = FastDateFormat.getDateInstance(3)
fastDateFormat1 = FastDateFormat.getTimeInstance(1)
locale0 = Locale.CHINESE
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test1833', 'PASSING', result)

# Test 2388
# --- translated method: test2388 ---
fastDateFormat0 = FastDateFormat.getDateInstance(3)
fastDateFormat1 = FastDateFormat.getTimeInstance(1)
locale0 = Locale.CHINESE
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test2388', 'PASSING', result)

# Test 2297
# --- translated method: test2297 ---
fastDateFormat0 = FastDateFormat.getDateInstance(3)
fastDateFormat1 = FastDateFormat.getTimeInstance(1)
locale0 = Locale.CHINESE
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test2297', 'PASSING', result)

# Test 2290
# --- translated method: test2290 ---
fastDateFormat0 = FastDateFormat.getDateInstance(3)
locale0 = Locale.PRC
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test2290', 'PASSING', result)

# Test 1627
# --- translated method: test1627 ---
int0 = 3
fastDateFormat0 = FastDateFormat.getDateInstance(3)
fastDateFormat1 = FastDateFormat.getTimeInstance(1)
locale0 = Locale.CHINESE
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test1627', 'PASSING', result)

# Test 1827
# --- translated method: test1827 ---
timeZone0 = TimeZone.getDefault()
locale0 = Locale.SIMPLIFIED_CHINESE
fastDateFormat0 = FastDateFormat.getInstance("", timeZone0, locale0)
timeZone1 = fastDateFormat0.getTimeZone()
locale1 = fastDateFormat0.getLocale()
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
fastDateFormat1 = FastDateFormat.getDateInstance(0)
mockGregorianCalendar0 = GregorianCalendar(timeZone0)
timeZone2 = TimeZone.getDefault()
locale2 = Locale.JAPANESE
result = oracle_getDateInstance(FastDateFormat, 0, timeZone1, locale2)
__record_result__('test1827', 'PASSING', result)

# Test 1689
# --- translated method: test1689 ---
string0 = "The validated array is empty"
simpleTimeZone0 = SimpleTimeZone((-1840), "The validated array is empty", 0, 0, 0, 0, 0, 0, 1, (-1840))
result = oracle_getDateInstance(FastDateFormat, 0, JObject(simpleTimeZone0, JClass("java.util.TimeZone")))
__record_result__('test1689', 'PASSING', result)

# Test 2026
# --- translated method: test2026 ---
fastDateFormat0 = FastDateFormat.getDateInstance(3)
fastDateFormat1 = FastDateFormat.getTimeInstance(1)
locale0 = Locale.CHINESE
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test2026', 'PASSING', result)

# Test 2168
# --- translated method: test2168 ---
result = oracle_getDateInstance(FastDateFormat, 3)
__record_result__('test2168', 'PASSING', result)

# Test 1822
# --- translated method: test1822 ---
fastDateFormat0 = FastDateFormat.getDateInstance(3)
fastDateFormat1 = FastDateFormat.getTimeInstance(1)
locale0 = Locale.CHINESE
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test1822', 'PASSING', result)

# Test 2314
# --- translated method: test2314 ---
fastDateFormat0 = FastDateFormat.getDateInstance(3)
fastDateFormat1 = FastDateFormat.getTimeInstance(1)
locale0 = Locale.CHINESE
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test2314', 'PASSING', result)

# Test 738
# --- translated method: test738 ---
int0 = 0
locale0 = Locale.KOREA
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test738', 'PASSING', result)

# Test 616
# --- translated method: test616 ---
locale0 = Locale.KOREA
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test616', 'PASSING', result)

# Test 533
# --- translated method: test533 ---
locale0 = Locale.KOREA
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test533', 'PASSING', result)

# Test 398
# --- translated method: test398 ---
int0 = 0
locale0 = Locale.KOREA
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test398', 'PASSING', result)

FastDateFormatClass = JClass("org.apache.commons.lang.time.FastDateFormat")
CalendarClass = JClass("java.util.Calendar")
StringBufferClass = JClass("java.lang.StringBuffer")

# Test 315
# --- translated method: test315 ---
timeZone0 = TimeZone.getDefault()
string0 = timeZone0.getDisplayName(False, 0)
locale0 = Locale.SIMPLIFIED_CHINESE
fastDateFormat0 = FastDateFormat.getInstance("", timeZone0, locale0)
timeZone1 = fastDateFormat0.getTimeZone()
locale1 = fastDateFormat0.getLocale()
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
fastDateFormat1 = FastDateFormat.getDateInstance(0)
mockGregorianCalendar0 = GregorianCalendar(timeZone0)
stringBuffer0 = applyRulesMethod.invoke(
    fastDateFormat0,
    mockGregorianCalendar0,
    None,   # this is Java null
)
timeZone2 = TimeZone.getDefault()
locale2 = Locale.JAPANESE
result = oracle_getDateInstance(FastDateFormat, 0, timeZone1, locale2)
__record_result__('test315', 'PASSING', result)

# Test 96
# --- translated method: test96 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.GERMANY
result = oracle_getDateInstance(FastDateFormat, 2, locale0)
__record_result__('test96', 'PASSING', result)

# Test 26
# --- translated method: test26 ---
fastDateFormat0 = FastDateFormat.getInstance()
mockDate0 = Date()
timeZone0 = TimeZone.getDefault()
result = oracle_getDateInstance(FastDateFormat, 0, timeZone0)
__record_result__('test26', 'PASSING', result)

# Test 22
# --- translated method: test22 ---
timeZone0 = TimeZone.getDefault()
string0 = timeZone0.getDisplayName(False, 0)
locale0 = Locale.SIMPLIFIED_CHINESE
fastDateFormat0 = FastDateFormat.getInstance("", timeZone0, locale0)
timeZone1 = fastDateFormat0.getTimeZone()
locale1 = fastDateFormat0.getLocale()
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
fastDateFormat1 = FastDateFormat.getDateInstance(0)
string1 = fastDateFormat1.toString()
result = oracle_getDateInstance(FastDateFormat, 3, timeZone0)
__record_result__('test22', 'PASSING', result)

# Test 52
# --- translated method: test52 ---
locale0 = Locale.FRANCE
fastDateFormat0 = FastDateFormat.getInstance("", locale0)
linkedList0 = LinkedList()
linkedHashSet0 = LinkedHashSet()
boolean0 = linkedHashSet0.add(locale0)
list0 = Locale.filter(linkedList0, linkedHashSet0)
simpleTimeZone0 = SimpleTimeZone(0, "")
result = oracle_getDateInstance(FastDateFormat, 1, JObject(simpleTimeZone0, JClass("java.util.TimeZone")))
__record_result__('test52', 'PASSING', result)

# Test 28
# --- translated method: test28 ---
int0 = 0
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test28', 'PASSING', result)

# Test 90
# --- translated method: test90 ---
locale0 = None
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, JObject(None, JClass("java.util.Locale")))
string0 = ""
timeZone0 = TimeZone.getTimeZone("")
zoneId0 = timeZone0.toZoneId()
boolean0 = timeZone0.observesDaylightTime()
timeZone1 = TimeZone.getTimeZone(zoneId0)
zoneId1 = timeZone1.toZoneId()
result = oracle_getDateInstance(FastDateFormat, 0, timeZone0, JObject(None, JClass("java.util.Locale")))
__record_result__('test90', 'PASSING', result)

# Test 1938
# --- translated method: test1938 ---
timeZone0 = TimeZone.getTimeZone("")
locale0 = None
result = oracle_getDateInstance(FastDateFormat, 1, timeZone0, JObject(None, JClass("java.util.Locale")))
__record_result__('test1938', 'PASSING', result)

# Test 1510
# --- translated method: test1510 ---
timeZone0 = TimeZone.getDefault()
TimeZone.setDefault(timeZone0)
fastDateFormat0 = FastDateFormat.getInstance("", timeZone0)
result = oracle_getDateInstance(FastDateFormat, 1, timeZone0)
__record_result__('test1510', 'PASSING', result)

# Test 1785
# --- translated method: test1785 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1785', 'PASSING', result)

# Test 1158
# --- translated method: test1158 ---
int0 = 0
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1158', 'PASSING', result)

# Test 1970
# --- translated method: test1970 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1970', 'PASSING', result)

# Test 1730
# --- translated method: test1730 ---
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1730', 'PASSING', result)

# Test 2002
# --- translated method: test2002 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
mockDate0 = Date()
string0 = fastDateFormat0.format(JObject(mockDate0, JClass("java.util.Date")))
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
boolean1 = fastDateFormat0.getTimeZoneOverridesCalendar()
locale0 = Locale.KOREAN
locale1 = locale0.stripExtensions()
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 3, locale0)
timeZone0 = TimeZone.getTimeZone("Friday, February 14, 2014")
fastDateFormat2 = FastDateFormat.getInstance("", timeZone0)
result = oracle_getDateInstance(FastDateFormat, 3, locale0)
__record_result__('test2002', 'PASSING', result)

# Test 1856
# --- translated method: test1856 ---
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1856', 'PASSING', result)

# Test 1978
# --- translated method: test1978 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1978', 'PASSING', result)

# Test 1554
# --- translated method: test1554 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1554', 'PASSING', result)

# Test 1417
# --- translated method: test1417 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1417', 'PASSING', result)

# Test 1193
# --- translated method: test1193 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1193', 'PASSING', result)

# Test 945
# --- translated method: test945 ---
locale0 = Locale.KOREAN
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0)
string0 = fastDateFormat0.toString()
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test945', 'PASSING', result)

# Test 50
# --- translated method: test50 ---
fastDateFormat0 = FastDateFormat.getInstance()
#fastDateFormat0.init()
locale0 = Locale.JAPAN
result = oracle_getDateInstance(FastDateFormat, 2, locale0)
__record_result__('test50', 'PASSING', result)

# Test 26
# --- translated method: test26_dup1 ---
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test26', 'PASSING', result)

# Test 2123
# --- translated method: test2123 ---
result = oracle_getDateInstance(FastDateFormat, 1, JObject(None, JClass("java.util.TimeZone")))
__record_result__('test2123', 'PASSING', result)

# Test 78
# --- translated method: test78_dup1 ---
simpleTimeZone0 = SimpleTimeZone(0, "[Defects4J_BugReport_Violation]")
result = oracle_getDateInstance(FastDateFormat, 0, JObject(simpleTimeZone0, JClass("java.util.TimeZone")))
__record_result__('test78', 'PASSING', result)

# Test 60
# --- translated method: test60 ---
locale0 = Locale.GERMANY
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test60', 'PASSING', result)

# Test 406
# --- translated method: test406 ---
int0 = 1
timeZone0 = None
result = oracle_getDateInstance(FastDateFormat, 1, JObject(None, JClass("java.util.TimeZone")))
__record_result__('test406', 'PASSING', result)

# Test 921
# --- translated method: test921 ---
int0 = 0
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test921', 'PASSING', result)

# Test 612
# --- translated method: test612 ---
int0 = 0
timeZone0 = None
result = oracle_getDateInstance(FastDateFormat, 0, JObject(None, JClass("java.util.TimeZone")))
__record_result__('test612', 'PASSING', result)

# Test 296
# --- translated method: test296 ---
timeZone0 = None
result = oracle_getDateInstance(FastDateFormat, 0, JObject(None, JClass("java.util.TimeZone")))
__record_result__('test296', 'PASSING', result)

# Test 142
# --- translated method: test142 ---
timeZone0 = TimeZone.getDefault()
locale0 = Locale.CANADA
result = oracle_getDateInstance(FastDateFormat, 1, timeZone0, locale0)
__record_result__('test142', 'PASSING', result)

# Test 2346
# --- translated method: test2346 ---
locale0 = Locale.CHINESE
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test2346', 'PASSING', result)

# Test 3833
# --- translated method: test3833 ---
locale0 = Locale.KOREA
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test3833', 'PASSING', result)

# Test 3717
# --- translated method: test3717 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.CHINA
fastDateFormat1 = FastDateFormat.getInstance("", locale0)
string0 = "\"6NEo(9"
fastDateFormat2 = FastDateFormat.getDateInstance(0)
result = oracle_getDateInstance(FastDateFormat, 3)
__record_result__('test3717', 'PASSING', result)

# Test 2850
# --- translated method: test2850 ---
locale0 = Locale.CHINESE
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test2850', 'PASSING', result)

# Test 2817
# --- translated method: test2817 ---
locale0 = Locale.CHINESE
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test2817', 'PASSING', result)

# Test 3316
# --- translated method: test3316 ---
locale0 = Locale.KOREA
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test3316', 'PASSING', result)

# Test 2082
# --- translated method: test2082 ---
locale0 = Locale.CHINESE
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test2082', 'PASSING', result)

# Test 3663
# --- translated method: test3663 ---
locale0 = Locale.CHINESE
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test3663', 'PASSING', result)

# Test 1408
# --- translated method: test1408 ---
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1408', 'PASSING', result)

# Test 3516
# --- translated method: test3516 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
locale0 = Locale.GERMAN
string0 = locale0.getDisplayCountry()
boolean0 = locale0.hasExtensions()
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test3516', 'PASSING', result)

# Test 2811
# --- translated method: test2811 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
locale0 = Locale.GERMAN
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test2811', 'PASSING', result)

# Test 2733
# --- translated method: test2733 ---
locale0 = Locale.KOREAN
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test2733', 'PASSING', result)

# Test 3885
# --- translated method: test3885 ---
locale0 = Locale.GERMAN
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test3885', 'PASSING', result)

# Test 2884
# --- translated method: test2884 ---
result = oracle_getDateInstance(FastDateFormat, 0, JObject(None, JClass("java.util.Locale")))
__record_result__('test2884', 'PASSING', result)

# Test 2612
# --- translated method: test2612 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.CHINA
fastDateFormat1 = FastDateFormat.getInstance("", locale0)
string0 = "\"6NEo(9"
fastDateFormat2 = FastDateFormat.getDateInstance(0)
result = oracle_getDateInstance(FastDateFormat, 3)
__record_result__('test2612', 'PASSING', result)

# Test 1947
# --- translated method: test1947 ---
int0 = 0
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1947', 'PASSING', result)

# Test 1820
# --- translated method: test1820 ---
locale0 = Locale.KOREA
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test1820', 'PASSING', result)

# Test 415
# --- translated method: test415 ---
fastDateFormat0 = FastDateFormat.getInstance()
locale0 = Locale.ITALIAN
result = oracle_getDateInstance(FastDateFormat, 3, locale0)
__record_result__('test415', 'PASSING', result)

# Test 308
# --- translated method: test308 ---
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test308', 'PASSING', result)

# Test 56
# --- translated method: test56_dup1 ---
locale0 = Locale.KOREA
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test56', 'PASSING', result)

# Test 54
# --- translated method: test54 ---
timeZone0 = TimeZone.getDefault()
result = oracle_getDateInstance(FastDateFormat, 0, timeZone0)
__record_result__('test54', 'PASSING', result)

# Test 52
# --- translated method: test52_dup1 ---
locale0 = Locale.ENGLISH
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test52', 'PASSING', result)

# Test 2746
# --- translated method: test2746 ---
locale0 = Locale.KOREA
result = oracle_getDateInstance(FastDateFormat, 0, locale0)
__record_result__('test2746', 'PASSING', result)

# Test 2359
# --- translated method: test2359 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
locale0 = Locale.ENGLISH
fastDateFormat1 = FastDateFormat.getDateInstance(2)
result = oracle_getDateInstance(FastDateFormat, 1)
__record_result__('test2359', 'PASSING', result)

# Test 1760
# --- translated method: test1760 ---
locale0 = Locale.PRC
result = oracle_getDateInstance(FastDateFormat, 1, locale0)
__record_result__('test1760', 'PASSING', result)

# Test 1682
# --- translated method: test1682 ---
locale0 = Locale.PRC
result = oracle_getDateInstance(FastDateFormat, 1, locale0)
__record_result__('test1682', 'PASSING', result)

# Test 2390
# --- translated method: test2390 ---
locale0 = Locale.ENGLISH
result = oracle_getDateInstance(FastDateFormat, 1, locale0)
__record_result__('test2390', 'PASSING', result)

# Test 2474
# --- translated method: test2474 ---
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test2474', 'PASSING', result)

# Test 2229
# --- translated method: test2229 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test2229', 'PASSING', result)

# Test 1738
# --- translated method: test1738 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1738', 'PASSING', result)

# Test 2643
# --- translated method: test2643 ---
locale0 = None
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test2643', 'PASSING', result)

# Test 2586
# --- translated method: test2586 ---
locale0 = Locale.ENGLISH
result = oracle_getDateInstance(FastDateFormat, 1, locale0)
__record_result__('test2586', 'PASSING', result)

# Test 2331
# --- translated method: test2331 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
locale0 = Locale.ENGLISH
fastDateFormat1 = FastDateFormat.getDateInstance(2)
result = oracle_getDateInstance(FastDateFormat, 1)
__record_result__('test2331', 'PASSING', result)

# Test 2260
# --- translated method: test2260 ---
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test2260', 'PASSING', result)

# Test 2857
# --- translated method: test2857 ---
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test2857', 'PASSING', result)

# Test 1662
# --- translated method: test1662 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1662', 'PASSING', result)

# Test 1483
# --- translated method: test1483 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1483', 'PASSING', result)

# Test 1469
# --- translated method: test1469 ---
locale0 = Locale.PRC
result = oracle_getDateInstance(FastDateFormat, 1, locale0)
__record_result__('test1469', 'PASSING', result)

# Test 1468
# --- translated method: test1468 ---
locale0 = Locale.PRC
result = oracle_getDateInstance(FastDateFormat, 1, locale0)
__record_result__('test1468', 'PASSING', result)

# Test 1018
# --- translated method: test1018 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
string0 = ""
string1 = ""
simpleTimeZone0 = SimpleTimeZone(0, "")
locale0 = Locale.TAIWAN
fastDateFormat1 = FastDateFormat.getInstance("", JObject(simpleTimeZone0, JClass("java.util.TimeZone")), locale0)
locale1 = fastDateFormat0.getLocale()
string2 = locale0.toLanguageTag()
int0 = fastDateFormat1.getMaxLengthEstimate()
fastDateFormat2 = FastDateFormat.getDateTimeInstance(1, 1)
zoneOffset0 = ZoneOffset.MIN
zoneId0 = zoneOffset0.normalized()
zoneId1 = zoneId0.normalized()
timeZone0 = TimeZone.getTimeZone(zoneId0)
locale2 = locale1.stripExtensions()
result = oracle_getDateInstance(FastDateFormat, 2, timeZone0, locale2)
__record_result__('test1018', 'PASSING', result)

# Test 981
# --- translated method: test981 ---
locale0 = Locale.SIMPLIFIED_CHINESE
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)
string0 = ""
intArray0 = JArray(JInt)(6)
intArray0[4] = 2
intArray0[1] = 1
intArray0[2] = 1
intArray0[4] = 1
fastDateFormat1 = FastDateFormat.getInstance("")
timeZone0 = None
result = oracle_getDateInstance(FastDateFormat, 1, JObject(None, JClass("java.util.TimeZone")))
__record_result__('test981', 'PASSING', result)

# Test 978
# --- translated method: test978 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test978', 'PASSING', result)

# Test 381
# --- translated method: test381 ---
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test381', 'PASSING', result)

# Test 366
# --- translated method: test366 ---
locale0 = Locale.PRC
fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0)
string0 = ""
intArray0 = JArray(JInt)(6)
intArray0[0] = 2
intArray0[1] = 1
intArray0[2] = 1
intArray0[4] = 1
fastDateFormat1 = FastDateFormat.getInstance("")
result = oracle_getDateInstance(FastDateFormat, 1, JObject(None, JClass("java.util.TimeZone")))
__record_result__('test366', 'PASSING', result)

# Test 90
# --- translated method: test90_dup2 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, JObject(None, JClass("java.util.Locale")))
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test90', 'PASSING', result)

# Test 36
# --- translated method: test36 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
string0 = ""
string1 = ""
simpleTimeZone0 = SimpleTimeZone(0, "")
locale0 = Locale.TAIWAN
fastDateFormat1 = FastDateFormat.getInstance("", JObject(simpleTimeZone0, JClass("java.util.TimeZone")), locale0)
locale1 = fastDateFormat0.getLocale()
string2 = locale0.toLanguageTag()
int0 = fastDateFormat1.getMaxLengthEstimate()
fastDateFormat2 = FastDateFormat.getDateInstance(0, JObject(simpleTimeZone0, JClass("java.util.TimeZone")))
zoneOffset0 = ZoneOffset.MIN
zoneId0 = zoneOffset0.normalized()
zoneId1 = zoneId0.normalized()
timeZone0 = TimeZone.getTimeZone(zoneId0)
locale2 = locale1.stripExtensions()
result = oracle_getDateInstance(FastDateFormat, 2, timeZone0, locale2)
__record_result__('test36', 'PASSING', result)

# Test 6
# --- translated method: test6_dup1 ---
locale0 = Locale.PRC
result = oracle_getDateInstance(FastDateFormat, 1, locale0)
__record_result__('test6', 'PASSING', result)

# Test 100
# --- translated method: test100 ---
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test100', 'PASSING', result)

# Test 80
# --- translated method: test80 ---
result = oracle_getDateInstance(FastDateFormat, 1)
__record_result__('test80', 'PASSING', result)

# Test 22
# --- translated method: test22_dup1 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
timeZone0 = fastDateFormat0.getTimeZone()
result = oracle_getDateInstance(FastDateFormat, 3)
__record_result__('test22', 'PASSING', result)

# Test 10
# --- translated method: test10_dup2 ---
int0 = 0
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test10', 'PASSING', result)
