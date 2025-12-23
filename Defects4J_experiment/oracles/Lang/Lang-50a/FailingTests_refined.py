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
CharSequence = JClass("java.lang.CharSequence")

__record_result__('testunknown', 'FAILING', '__no_mut_call_found__')
# Test 1593
# --- translated method: test1593 ---
zoneOffset0 = ZoneOffset.MIN
timeZone0 = TimeZone.getTimeZone(JObject(zoneOffset0, JClass("java.time.ZoneId")))
locale0 = Locale.GERMANY
Locale.setDefault(locale0)
locale1 = Locale.UK
string0 = locale0.getDisplayName(locale1)
string1 = locale0.getDisplayScript()
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, timeZone0, locale0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1593', 'FAILING', result)

# Test 8393
# --- translated method: test8393 ---
fastDateFormat0 = FastDateFormat.getDateInstance(1)
locale0 = Locale.UK
linkedList0 = LinkedList()
set0 = ZoneId.getAvailableZoneIds()
locale_FilteringMode0 = Locale.FilteringMode.MAP_EXTENDED_RANGES
timeZone0 = TimeZone.getTimeZone("MMMM d, yyy h:mm:ss az")
timeZone0.setID(")b2iNRc JIwVuolfYnk")
fastDateFormat1 = FastDateFormat.getDateTimeInstance(3, 1, locale0)
stringArray0 = Locale.getISOCountries()
locale1 = Locale.CHINA
timeZone1 = TimeZone.getTimeZone("MMMM d, yyyy h:mm:ss a z")
timeZone2 = TimeZone.getTimeZone("MMMM d, yyy h:mm:ss az")
fastDateFormat2 = FastDateFormat.getDateInstance(1, JObject(None, JClass("java.util.TimeZone")))
linkedList1 = LinkedList()
set1 = Calendar.getAvailableCalendarTypes()
Locale.setDefault(locale0)
locale_FilteringMode1 = Locale.FilteringMode.IGNORE_EXTENDED_RANGES
string0 = locale0.getDisplayScript(locale1)
string1 = Locale.lookupTag(linkedList1, set1)
fastDateFormat3 = FastDateFormat.getDateInstance(1, timeZone0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 1)
__record_result__('test8393', 'FAILING', result)

# Test 7355
# --- translated method: test7355 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
timeZone0 = TimeZone.getDefault()
locale0 = Locale("MA ", "Bl", "=A3pCRWNr^nS+DZN")
locale1 = locale0.stripExtensions()
locale2 = Locale.CHINA
timeZone1 = TimeZone.getTimeZone("f")
linkedList0 = LinkedList()
set0 = Calendar.getAvailableCalendarTypes()
locale_FilteringMode0 = Locale.FilteringMode.REJECT_EXTENDED_RANGES
locale3 = Locale.forLanguageTag("Bl")
Locale.setDefault(locale1)
linkedList1 = LinkedList()
string0 = locale1.getDisplayScript(locale0)
string1 = Locale.lookupTag(linkedList0, set0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test7355', 'FAILING', result)

# Test 6369
# --- translated method: test6369 ---
fastDateFormat0 = FastDateFormat.getDateInstance(1)
locale0 = Locale.UK
linkedList0 = LinkedList()
set0 = ZoneId.getAvailableZoneIds()
locale_FilteringMode0 = Locale.FilteringMode.MAP_EXTENDED_RANGES
timeZone0 = TimeZone.getTimeZone("MMMM d, yyyy h:mm:ss a z")
timeZone0.setID(")b2iNRc JIwVuolfYnk")
fastDateFormat1 = FastDateFormat.getDateTimeInstance(3, 1, locale0)
stringArray0 = Locale.getISOCountries()
locale1 = Locale.CHINA
timeZone1 = TimeZone.getTimeZone("MMMM d, yyyy h:mm:ss a z")
timeZone2 = TimeZone.getTimeZone("MMMM d, yyyy h:mm:ss a z")
fastDateFormat2 = FastDateFormat.getDateInstance(1, JObject(None, JClass("java.util.TimeZone")))
linkedList1 = LinkedList()
set1 = Calendar.getAvailableCalendarTypes()
Locale.setDefault(locale0)
locale_FilteringMode1 = Locale.FilteringMode.IGNORE_EXTENDED_RANGES
string0 = locale0.getDisplayScript(locale1)
string1 = Locale.lookupTag(linkedList1, set1)
fastDateFormat3 = FastDateFormat.getDateInstance(1, timeZone0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 1)
__record_result__('test6369', 'FAILING', result)

# Test 8485
# --- translated method: test8485 ---
fastDateFormat0 = FastDateFormat.getDateInstance(1)
locale0 = Locale.UK
linkedList0 = LinkedList()
set0 = ZoneId.getAvailableZoneIds()
timeZone0 = TimeZone.getTimeZone("MMMM d, yyyy h:mm:ss a z")
timeZone0.setID(")b2iNRc JIwVuolfYnk")
fastDateFormat1 = FastDateFormat.getDateTimeInstance(3, 1, locale0)
stringArray0 = Locale.getISOCountries()
locale1 = Locale.CHINA
timeZone1 = TimeZone.getTimeZone("MMMM d, yyyy h:mm:ss a z")
fastDateFormat2 = FastDateFormat.getDateInstance(1, JObject(None, JClass("java.util.TimeZone")))
linkedList1 = LinkedList()
set1 = Calendar.getAvailableCalendarTypes()
Locale.setDefault(locale0)
locale_FilteringMode0 = Locale.FilteringMode.IGNORE_EXTENDED_RANGES
string0 = locale0.getDisplayScript(locale1)
string1 = Locale.lookupTag(linkedList1, set1)
fastDateFormat3 = FastDateFormat.getDateInstance(1, timeZone0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 1)
__record_result__('test8485', 'FAILING', result)

# Test 5991
# --- translated method: test5991 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test5991', 'FAILING', result)

# Test 3013
# --- translated method: test3013 ---
locale0 = Locale.FRANCE
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)
locale1 = fastDateFormat0.getLocale()
mockGregorianCalendar0 = GregorianCalendar()
stringBuffer0 = StringBuffer("%|*A")
Locale.setDefault(locale0)
stringArray0 = Locale.getISOLanguages()
fastDateFormat1 = FastDateFormat.getDateInstance(0)
int0 = fastDateFormat1.hashCode()
locale2 = Locale.CANADA_FRENCH
string0 = locale2.getDisplayVariant(locale0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test3013', 'FAILING', result)

# Test 2824
# --- translated method: test2824 ---
timeZone0 = TimeZone.getTimeZone("U,)3")
locale0 = Locale.KOREAN
string0 = locale0.getDisplayVariant()
Locale.setDefault(locale0)
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)
stringArray0 = Locale.getISOLanguages()
fastDateFormat1 = FastDateFormat.getDateInstance(2, locale0)
int0 = fastDateFormat1.hashCode()
locale1 = Locale.CANADA_FRENCH
string1 = locale1.getDisplayVariant(locale0)
parsePosition0 = ParsePosition(1)
object0 = fastDateFormat1.parseObject("", parsePosition0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 1)
__record_result__('test2824', 'FAILING', result)

# Test 602
# --- translated method: test602 ---
locale0 = Locale.FRANCE
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)
locale1 = fastDateFormat0.getLocale()
mockGregorianCalendar0 = GregorianCalendar()
stringBuffer0 = StringBuffer("%|*A")
Locale.setDefault(locale0)
stringArray0 = Locale.getISOLanguages()
fastDateFormat1 = FastDateFormat.getDateInstance(2, locale0)
int0 = fastDateFormat1.hashCode()
locale2 = Locale.CANADA_FRENCH
string0 = locale2.getDisplayVariant(locale0)
parsePosition0 = ParsePosition(3)
object0 = fastDateFormat0.parseObject("%|*A", parsePosition0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test602', 'FAILING', result)

# Test 1102
# --- translated method: test1102 ---
int0 = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1102', 'FAILING', result)

# Test 1181
# --- translated method: test1181 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
int0 = (-1)
fieldPosition0 = FieldPosition(None, 0)
int1 = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1181', 'FAILING', result)

# Test 1954
# --- translated method: test1954 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
fieldPosition0 = FieldPosition(None, 0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1954', 'FAILING', result)

# Test 1614
# --- translated method: test1614 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1614', 'FAILING', result)

# Test 5225
# --- translated method: test5225 ---
locale0 = Locale(" vT", " vT")
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)
fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 3)
locale1 = Locale.CHINESE
locale2 = locale1.stripExtensions()
Locale.setDefault(locale0)
string0 = locale0.getDisplayLanguage(locale1)
decimalFormat0 = DecimalFormat(" vT")
simpleTimeZone0 = SimpleTimeZone(1, " vT")
locale3 = Locale.JAPAN
locale4 = fastDateFormat0.getLocale()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test5225', 'FAILING', result)

# Test 36
# --- translated method: test36 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test36', 'FAILING', result)

# Test 6692
# --- translated method: test6692 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1)
locale0 = Locale.CHINESE
locale1 = Locale.KOREAN
Locale.setDefault(locale1)
fastDateFormat1 = FastDateFormat.getDateInstance(1, locale1)
int0 = fastDateFormat1.hashCode()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 2)
__record_result__('test6692', 'FAILING', result)

# Test 6812
# --- translated method: test6812 ---
locale0 = Locale.US
locale1 = Locale.TRADITIONAL_CHINESE
string0 = locale1.getDisplayName()
Locale.setDefault(locale1)
locale2 = locale0.stripExtensions()
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale2)
int0 = fastDateFormat0.hashCode()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test6812', 'FAILING', result)

# Test 5944
# --- translated method: test5944 ---
locale0 = Locale.US
string0 = locale0.getDisplayName()
Locale.setDefault(locale0)
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)
int0 = fastDateFormat0.hashCode()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test5944', 'FAILING', result)

# Test 6640
# --- translated method: test6640 ---
mockSimpleDateFormat0 = SimpleDateFormat("yyyy'\u5E74'M'\u6708'd'\u65E5' ahh'\u6642'mm'\u5206'ss'\u79D2'")
locale0 = Locale("w?P@zNPC", "w?P@zNPC")
Locale.setDefault(locale0)
set0 = locale0.getUnicodeLocaleKeys()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test6640', 'FAILING', result)

# Test 4882
# --- translated method: test4882 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
mockSimpleDateFormat0 = SimpleDateFormat()
locale0 = Locale("", "dd/MM/yy")
Locale.setDefault(locale0)
int0 = 68
mockSimpleDateFormat0.setTimeZone(JObject(None, JClass("java.util.TimeZone")))
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 94
result = oracle_getDateInstance(FastDateFormat, 94)
__record_result__('test4882', 'FAILING', result)


# Test 6640
# --- translated method: test6640 ---
mockSimpleDateFormat0 = SimpleDateFormat("yyyy'\u5E74'M'\u6708'd'\u65E5' ahh'\u6642'mm'\u5206'ss'\u79D2'")
locale0 = Locale("w?P@zNPC", "w?P@zNPC")
Locale.setDefault(locale0)
set0 = locale0.getUnicodeLocaleKeys()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test6640', 'FAILING', result)

# Test 9313
# --- translated method: test9313 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
mockGregorianCalendar0 = GregorianCalendar(1, (-710), 0, 48, (-710), 0)
linkedList0 = LinkedList()
linkedHashSet0 = LinkedHashSet()
locale0 = Locale.lookup(linkedList0, linkedHashSet0)
fastDateFormat1 = FastDateFormat.getDateInstance(1)
locale1 = Locale.CANADA
zoneOffset0 = ZoneOffset.MIN
locale2 = Locale.ENGLISH
locale3 = Locale.PRC
Locale.setDefault(locale3)
timeZone0 = TimeZone.getTimeZone(JObject(zoneOffset0, JClass("java.time.ZoneId")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 1)
__record_result__('test9313', 'FAILING', result)

# Test 905
# --- translated method: test905 ---
locale0 = Locale.GERMAN
locale1 = locale0.stripExtensions()
int0 = 39
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 1)
__record_result__('test905', 'FAILING', result)

# Test 2367
# --- translated method: test2367 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
intArray0 = JArray(JInt)(7)
string0 = fastDateFormat0.toString()
intArray0[0] = 0
intArray0[1] = 0
intArray0[0] = 3
intArray0[3] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test2367', 'FAILING', result)

# Test 2323
# --- translated method: test2323 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
linkedList0 = LinkedList()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test2323', 'FAILING', result)

# Test 1311
# --- translated method: test1311 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1311', 'FAILING', result)

# Test 1916
# --- translated method: test1916 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
intArray0 = JArray(JInt)(7)
string0 = fastDateFormat0.toString()
intArray0[0] = 0
intArray0[1] = 0
intArray0[2] = 3
intArray0[3] = 0
intArray0[4] = 0
intArray0[5] = 3
intArray0[6] = 3
fastDateFormat1 = FastDateFormat.getDateInstance(3)
locale0 = Locale.JAPANESE
locale1 = Locale("JMy_lVqvNwPKok")
string2 = locale0.getDisplayName(locale1)
set0 = locale1.getUnicodeLocaleKeys()
locale2 = locale1.stripExtensions()
fastDateFormat2 = FastDateFormat.getDateInstance(0, locale0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1916', 'FAILING', result)

# Test 664
# --- translated method: test664 ---
intArray0 = JArray(JInt)(7)
intArray0[1] = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test664', 'FAILING', result)

# Test 3952
# --- translated method: test3952 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 0)
mockDate0 = Date(1, 3, 3, 0, 1)
decimalFormat0 = DecimalFormat()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test3952', 'FAILING', result)

# Test 1426
# --- translated method: test1426 ---
int0 = 1
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 0)
mockDate0 = Date(1, 3, 3, 945, (-1497))
decimalFormat0 = DecimalFormat()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1426', 'FAILING', result)

# Test 1782
# --- translated method: test1782 ---
zoneOffset0 = ZoneOffset.MAX
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1782', 'FAILING', result)

# Test 3908
# --- translated method: test3908 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 0)
#list0 = fastDateFormat0.parsePattern()
mockDate0 = Date(0, 2, 1, 1, (-1497), 3)
decimalFormat0 = DecimalFormat()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test3908', 'FAILING', result)

# Test 2550
# --- translated method: test2550 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 0)
mockDate0 = Date(0, 2, 1, 1, (-1497), 3)
decimalFormat0 = DecimalFormat()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test2550', 'FAILING', result)

# Test 3922
# --- translated method: test3922 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 0)
mockDate0 = Date(1, 3, 3, 945, (-1497))
decimalFormat0 = DecimalFormat()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test3922', 'FAILING', result)

# Test 2001
# --- translated method: test2001 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test2001', 'FAILING', result)

# Test 7927
# --- translated method: test7927 ---
locale0 = Locale.ROOT
Locale.setDefault(locale0)
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test7927', 'FAILING', result)

# Test 11685
# --- translated method: test11685 ---
fastDateFormat0 = FastDateFormat.getInstance("", JObject(None, JClass("java.util.Locale")))
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 3)
fastDateFormat2 = FastDateFormat.getDateInstance(3)
stringWriter0 = StringWriter()
stringWriter1 = stringWriter0.append(JObject("", CharSequence))
stringBuffer0 = stringWriter1.getBuffer()
stringBuffer1 = fastDateFormat2.format((JLong(-112)), stringBuffer0)
fastDateFormat3 = FastDateFormat.getDateInstance(2)
boolean0 = fastDateFormat1.equals(fastDateFormat0)
locale0 = Locale("", "H' h 'mm z", "[")
set0 = locale0.getUnicodeLocaleKeys()
Locale.setDefault(locale0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 2)
__record_result__('test11685', 'FAILING', result)

# Test 16886
# --- translated method: test16886 ---
locale0 = Locale.US
fastDateFormat0 = FastDateFormat.getInstance("", locale0)
fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 1)
locale1 = Locale.ROOT
locale2 = Locale.ITALY
Locale.setDefault(locale2)
locale_Category0 = Locale.Category.FORMAT
Locale.setDefault(locale_Category0, locale0)
locale3 = Locale.GERMAN
fastDateFormat2 = FastDateFormat.getDateInstance(0, locale2)
fastDateFormat3 = FastDateFormat.getDateTimeInstance(2, 1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test16886', 'FAILING', result)

# Test 14215
# --- translated method: test14215 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
linkedList0 = LinkedList()
linkedList1 = LinkedList()
locale0 = Locale.JAPANESE
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
Locale.setDefault(locale0)
locale_Category0 = Locale.Category.FORMAT
Locale.setDefault(locale_Category0, locale0)
locale1 = Locale.GERMAN
fastDateFormat1 = FastDateFormat.getTimeInstance(0)
fastDateFormat2 = FastDateFormat.getDateTimeInstance(0, 0)
locale2 = Locale.CHINESE
mockGregorianCalendar0 = GregorianCalendar()
string0 = fastDateFormat0.format(JObject(mockGregorianCalendar0, JClass("java.util.Calendar")))
string1 = locale0.getDisplayScript(locale1)
string2 = locale0.toLanguageTag()
fieldPosition0 = FieldPosition(None)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test14215', 'FAILING', result)

# Test 13535
# --- translated method: test13535 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
linkedList0 = LinkedList()
linkedList1 = LinkedList()
locale0 = Locale.JAPANESE
boolean0 = linkedList1.add(locale0)
Locale.setDefault(locale0)
locale_Category0 = Locale.Category.DISPLAY
Locale.setDefault(locale_Category0, locale0)
locale1 = Locale.GERMAN
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 0)
mockGregorianCalendar0 = GregorianCalendar()
string0 = fastDateFormat0.format(JObject(mockGregorianCalendar0, JClass("java.util.Calendar")))
string1 = fastDateFormat0.format(JObject(mockGregorianCalendar0, JClass("java.util.Calendar")))
string2 = locale0.getDisplayScript(locale1)
string3 = locale1.toLanguageTag()
fieldPosition0 = FieldPosition(None)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 3)
__record_result__('test13535', 'FAILING', result)

# Test 13502
# --- translated method: test13502 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
linkedList0 = LinkedList()
locale0 = Locale.JAPANESE
boolean0 = linkedList0.add(locale0)
Locale.setDefault(locale0)
locale_Category0 = Locale.Category.DISPLAY
Locale.setDefault(locale_Category0, locale0)
locale1 = Locale.GERMAN
string0 = locale0.getDisplayLanguage()
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 0)
locale2 = Locale.CHINESE
mockGregorianCalendar0 = GregorianCalendar()
string1 = fastDateFormat0.format(JObject(mockGregorianCalendar0, JClass("java.util.Calendar")))
string2 = locale0.getDisplayScript(locale1)
fieldPosition0 = FieldPosition(None)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test13502', 'FAILING', result)

# Test 12909
# --- translated method: test12909 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
linkedList0 = LinkedList()
linkedList1 = LinkedList()
locale0 = Locale.JAPANESE
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
Locale.setDefault(locale0)
locale_Category0 = Locale.Category.DISPLAY
Locale.setDefault(locale_Category0, locale0)
locale1 = Locale.GERMAN
fastDateFormat1 = FastDateFormat.getTimeInstance(0)
fastDateFormat2 = FastDateFormat.getDateTimeInstance(0, 0)
locale2 = Locale.CHINESE
mockGregorianCalendar0 = GregorianCalendar()
string0 = fastDateFormat0.format(JObject(mockGregorianCalendar0, JClass("java.util.Calendar")))
string1 = locale0.getDisplayScript(locale1)
string2 = locale0.toLanguageTag()
fieldPosition0 = FieldPosition(None)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 2)
__record_result__('test12909', 'FAILING', result)

# Test 12626
# --- translated method: test12626 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
linkedList0 = LinkedList()
linkedList1 = LinkedList()
locale0 = Locale.JAPANESE
boolean0 = linkedList1.add(locale0)
Locale.setDefault(locale0)
locale_Category0 = Locale.Category.DISPLAY
Locale.setDefault(locale_Category0, locale0)
locale1 = Locale.GERMAN
fastDateFormat1 = FastDateFormat.getTimeInstance(0)
object0 = locale1.clone()
fastDateFormat2 = FastDateFormat.getDateTimeInstance(0, 0)
locale2 = Locale.CHINESE
mockGregorianCalendar0 = GregorianCalendar()
string0 = fastDateFormat0.format(JObject(mockGregorianCalendar0, JClass("java.util.Calendar")))
string1 = locale0.getDisplayScript(locale1)
string2 = locale0.toLanguageTag()
fieldPosition0 = FieldPosition(None)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test12626', 'FAILING', result)

# Test 12608
# --- translated method: test12608 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
linkedList0 = LinkedList()
linkedList1 = LinkedList()
locale0 = Locale.JAPANESE
boolean0 = linkedList1.add(locale0)
Locale.setDefault(locale0)
locale_Category0 = Locale.Category.DISPLAY
Locale.setDefault(locale_Category0, locale0)
locale1 = Locale.GERMAN
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 0)
locale2 = Locale.CHINESE
mockGregorianCalendar0 = GregorianCalendar()
string0 = fastDateFormat0.format(JObject(mockGregorianCalendar0, JClass("java.util.Calendar")))
string1 = locale0.getDisplayScript(locale1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test12608', 'FAILING', result)

# Test 12390
# --- translated method: test12390 ---
locale0 = Locale.US
fastDateFormat0 = FastDateFormat.getInstance("", locale0)
object0 = locale0.clone()
fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 1)
locale1 = Locale.ROOT
locale2 = Locale.ITALY
linkedList0 = LinkedList()
set0 = Calendar.getAvailableCalendarTypes()
locale_FilteringMode0 = Locale.FilteringMode.AUTOSELECT_FILTERING
Locale.setDefault(locale2)
locale_Category0 = Locale.Category.FORMAT
Locale.setDefault(locale_Category0, locale0)
locale3 = Locale.GERMAN
fastDateFormat2 = FastDateFormat.getDateInstance(0, locale2)
fastDateFormat3 = FastDateFormat.getDateTimeInstance(2, 1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test12390', 'FAILING', result)

# Test 12267
# --- translated method: test12267 ---
locale0 = Locale.US
fastDateFormat0 = FastDateFormat.getInstance("", locale0)
object0 = locale0.clone()
fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 1)
locale1 = Locale.ROOT
locale2 = Locale.ITALY
Locale.setDefault(locale2)
locale_Category0 = Locale.Category.FORMAT
Locale.setDefault(locale_Category0, locale0)
locale3 = Locale.GERMAN
fastDateFormat2 = FastDateFormat.getDateInstance(0, locale2)
fastDateFormat3 = FastDateFormat.getDateTimeInstance(2, 1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test12267', 'FAILING', result)

# Test 11752
# --- translated method: test11752 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
linkedList0 = LinkedList()
linkedList1 = LinkedList()
locale0 = Locale.JAPANESE
boolean0 = linkedList1.add(locale0)
Locale.setDefault(locale0)
locale_Category0 = Locale.Category.DISPLAY
Locale.setDefault(locale_Category0, locale0)
locale1 = Locale.GERMAN
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 0)
mockGregorianCalendar0 = GregorianCalendar()
string0 = fastDateFormat0.format(JObject(mockGregorianCalendar0, JClass("java.util.Calendar")))
string1 = locale0.getDisplayScript(locale1)
string2 = locale0.toLanguageTag()
fieldPosition0 = FieldPosition(None)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test11752', 'FAILING', result)

# Test 11469
# --- translated method: test11469 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
linkedList0 = LinkedList()
linkedList1 = LinkedList()
locale0 = Locale.JAPANESE
boolean0 = linkedList1.add(locale0)
Locale.setDefault(locale0)
locale_Category0 = Locale.Category.DISPLAY
Locale.setDefault(locale_Category0, locale0)
locale1 = Locale.GERMAN
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 0)
locale2 = Locale.CHINESE
mockGregorianCalendar0 = GregorianCalendar()
string0 = fastDateFormat0.format(JObject(mockGregorianCalendar0, JClass("java.util.Calendar")))
string1 = locale0.getDisplayScript(locale1)
string2 = locale0.toLanguageTag()
fieldPosition0 = FieldPosition(None)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 3)
__record_result__('test11469', 'FAILING', result)

# Test 10700
# --- translated method: test10700 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
linkedList0 = LinkedList()
linkedList1 = LinkedList()
locale0 = Locale.JAPANESE
boolean0 = linkedList1.add(locale0)
Locale.setDefault(locale0)
locale_Category0 = Locale.Category.DISPLAY
Locale.setDefault(locale_Category0, locale0)
locale1 = Locale.GERMAN
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 0)
locale2 = Locale.CHINESE
mockGregorianCalendar0 = GregorianCalendar()
string0 = fastDateFormat0.format(JObject(mockGregorianCalendar0, JClass("java.util.Calendar")))
string1 = locale0.getDisplayScript(locale1)
string2 = locale0.toLanguageTag()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test10700', 'FAILING', result)

# Test 9399
# --- translated method: test9399 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
linkedList0 = LinkedList()
linkedList1 = LinkedList()
locale0 = Locale.JAPANESE
boolean0 = linkedList1.add(locale0)
Locale.setDefault(locale0)
locale_Category0 = Locale.Category.DISPLAY
Locale.setDefault(locale_Category0, locale0)
locale1 = Locale.GERMAN
fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 0)
locale2 = Locale.CHINESE
mockGregorianCalendar0 = GregorianCalendar()
string0 = fastDateFormat0.format(JObject(mockGregorianCalendar0, JClass("java.util.Calendar")))
string1 = locale0.getDisplayScript(locale1)
string2 = locale0.toLanguageTag()
fieldPosition0 = FieldPosition(None)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test9399', 'FAILING', result)

# Test 7929
# --- translated method: test7929 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
linkedList0 = LinkedList()
linkedList1 = LinkedList()
locale0 = Locale.JAPANESE
boolean0 = linkedList1.add(locale0)
Locale.setDefault(locale0)
locale_Category0 = Locale.Category.DISPLAY
Locale.setDefault(locale_Category0, locale0)
locale1 = Locale.GERMAN
fastDateFormat1 = FastDateFormat.getTimeInstance(0)
fastDateFormat2 = FastDateFormat.getDateTimeInstance(0, 0)
locale2 = Locale.CHINESE
mockGregorianCalendar0 = GregorianCalendar()
string0 = fastDateFormat0.format(JObject(mockGregorianCalendar0, JClass("java.util.Calendar")))
string1 = locale0.getDisplayScript(locale1)
string2 = locale0.toLanguageTag()
fieldPosition0 = FieldPosition(None)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test7929', 'FAILING', result)

# Test 6371
# --- translated method: test6371 ---
int0 = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test6371', 'FAILING', result)

# Test 5861
# --- translated method: test5861 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test5861', 'FAILING', result)

# Test 5138
# --- translated method: test5138 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test5138', 'FAILING', result)

# Test 4879
# --- translated method: test4879 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test4879', 'FAILING', result)

# Test 4866
# --- translated method: test4866 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test4866', 'FAILING', result)

# Test 3818
# --- translated method: test3818 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 3)
__record_result__('test3818', 'FAILING', result)

# Test 2524
# --- translated method: test2524 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test2524', 'FAILING', result)

# Test 1907
# --- translated method: test1907 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1907', 'FAILING', result)

# Test 1859
# --- translated method: test1859 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1859', 'FAILING', result)

# Test 1388
# --- translated method: test1388 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1388', 'FAILING', result)

# Test 895
# --- translated method: test895 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test895', 'FAILING', result)

# Test 655
# --- translated method: test655 ---
timeZone0 = TimeZone.getDefault()
locale0 = Locale.ROOT
Locale.setDefault(locale0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test655', 'FAILING', result)

# Test 193
# --- translated method: test193 ---
int0 = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test193', 'FAILING', result)

# Test 120
# --- translated method: test120 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test120', 'FAILING', result)

# Test 7912
# --- translated method: test7912 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 1)
locale0 = Locale.CANADA_FRENCH
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 3)
__record_result__('test7912', 'FAILING', result)

# Test 7846
# --- translated method: test7846 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 1)
locale0 = Locale.PRC
fastDateFormat2 = FastDateFormat.getDateInstance(3, locale0)
locale1 = Locale.PRC
fastDateFormat3 = FastDateFormat.getDateTimeInstance(1, 1, locale1)
fastDateFormat4 = FastDateFormat.getDateInstance(2)
zoneOffset0 = ZoneOffset.ofTotalSeconds((-1479))
timeZone0 = TimeZone.getTimeZone(JObject(zoneOffset0, JClass("java.time.ZoneId")))
int0 = (-786)
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 112
result = oracle_getDateInstance(FastDateFormat, 112, timeZone0, locale1)
__record_result__('test7846', 'FAILING', result)

# Test 7777
# --- translated method: test7777 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 3)
__record_result__('test7777', 'FAILING', result)


# Test 4482
# --- translated method: test4482 ---
locale0 = Locale.FRENCH
# Undeclared exception: java.lang.IllegalArgumentException
# Illegal date style 1886
result = oracle_getDateInstance(FastDateFormat, 1886, locale0)
__record_result__('test4482', 'FAILING', result)

# Test 7912
# --- translated method: test7912 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 1)
locale0 = Locale.CANADA_FRENCH
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 3)
__record_result__('test7912', 'FAILING', result)

# Test 7777
# --- translated method: test7777 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 3)
__record_result__('test7777', 'FAILING', result)

# Test 7522
# --- translated method: test7522 ---
locale0 = Locale.FRENCH
locale1 = Locale.GERMANY
string0 = locale1.getDisplayVariant(locale0)
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)
Locale.setDefault(locale0)
fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 2, locale1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test7522', 'FAILING', result)

# Test 1801
# --- translated method: test1801 ---
locale0 = Locale.ITALIAN
Locale.setDefault(locale0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 1)
__record_result__('test1801', 'FAILING', result)

# Test 6784
# --- translated method: test6784 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1)
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
simpleTimeZone0 =  SimpleTimeZone(3, "Xk;-(FT.[A7Rg4Sk")
locale0 = Locale.CHINA
locale1 = Locale.UK
locale2 =  Locale("Xk;-(FT.[A7Rg4Sk", "Xk;-(FT.[A7Rg4Sk", "Xk;-(FT.[A7Rg4Sk")
locale3 =  Locale("Xk;-(FT.[A7Rg4Sk")
locale4 = locale1.stripExtensions()
string0 = locale2.getScript()
stringArray0 = Locale.getISOLanguages()
string1 = locale1.getDisplayVariant(locale3)
Locale.setDefault(locale0)
locale5 = Locale.TRADITIONAL_CHINESE
intArray0 = JArray(JInt)(5)
intArray0[0] = 1
intArray0[1] = 1
intArray0[2] = 0
intArray0[3] = 1
intArray0[4] = 2
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 1)
__record_result__('test6784', 'FAILING', result)

# Test 5716
# --- translated method: test5716 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1)
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
simpleTimeZone0 =  SimpleTimeZone(3, "Xk;-(FT.[A7Rg4Sk")
locale0 = Locale.CHINA
locale1 = Locale.UK
locale2 =  Locale("Xk;-(FT.[A7Rg4Sk")
locale3 =  Locale("Xk;-(FT.[A7Rg4Sk")
string0 = locale2.getScript()
locale4 = Locale.forLanguageTag("")
stringArray0 = Locale.getISOLanguages()
string1 = locale1.getDisplayVariant(locale3)
Locale.setDefault(locale0)
locale5 = Locale.TRADITIONAL_CHINESE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 1)
__record_result__('test5716', 'FAILING', result)

# Test 4603
# --- translated method: test4603 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1)
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
simpleTimeZone0 =  SimpleTimeZone(3, "Xk;-(FT.[A7Rg4Sk")
locale0 = Locale.CHINA
locale1 = Locale.UK
locale2 =  Locale("Xk;-(FT.[A7Rg4Sk")
locale3 =  Locale("Xk;-(FT.[A7Rg4Sk")
string0 = locale2.getScript()
stringArray0 = Locale.getISOLanguages()
string1 = locale1.getDisplayVariant(locale3)
Locale.setDefault(locale0)
locale4 = Locale.TRADITIONAL_CHINESE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 1)
__record_result__('test4603', 'FAILING', result)

# Test 3701
# --- translated method: test3701 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1)
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
simpleTimeZone0 =  SimpleTimeZone(3, "Xk;-(FT.[A7Rg4Sk")
locale0 = Locale.CHINA
locale1 = Locale.UK
locale2 =  Locale("Xk;-(FT.[A7Rg4Sk")
locale3 = Locale.KOREA
string0 = locale2.getScript()
stringArray0 = Locale.getISOLanguages()
string1 = locale1.getDisplayVariant(locale3)
Locale.setDefault(locale0)
locale4 = Locale.TRADITIONAL_CHINESE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 1)
__record_result__('test3701', 'FAILING', result)

# Test 7095
# --- translated method: test7095 ---
locale0 = Locale.ENGLISH
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, locale0)
fastDateFormat1 = FastDateFormat.getDateInstance(1)
stringArray0 = Locale.getISOCountries()
locale1 = Locale(">")
string0 = locale0.getDisplayVariant(locale1)
locale2 = Locale.ROOT
locale3 = Locale.forLanguageTag("")
Locale.setDefault(locale3)
locale4 = Locale.US
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 3)
__record_result__('test7095', 'FAILING', result)

# Test 6870
# --- translated method: test6870 ---
locale0 = Locale.ENGLISH
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, locale0)
fastDateFormat1 = FastDateFormat.getDateInstance(1)
locale1 = Locale.CHINA
locale2 = Locale.UK
locale3 = Locale("")
locale4 = Locale.KOREA
string0 = locale4.getScript()
stringArray0 = Locale.getISOLanguages()
string1 = locale1.getDisplayVariant(locale4)
Locale.setDefault(locale3)
locale5 = Locale.TRADITIONAL_CHINESE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test6870', 'FAILING', result)

# Test 6451
# --- translated method: test6451 ---
locale0 = Locale.ENGLISH
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, locale0)
fastDateFormat1 = FastDateFormat.getDateInstance(1)
stringArray0 = Locale.getISOCountries()
locale1 = Locale(">")
string0 = locale0.getDisplayVariant(locale1)
locale2 = Locale.ROOT
Locale.setDefault(locale2)
locale3 = Locale.US
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test6451', 'FAILING', result)

# Test 4986
# --- translated method: test4986 ---
locale0 = Locale.ENGLISH
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, locale0)
fastDateFormat1 = FastDateFormat.getDateInstance(1)
stringArray0 = Locale.getISOLanguages()
locale1 = Locale(">")
string0 = locale0.getDisplayVariant(locale1)
locale2 = Locale.ROOT
Locale.setDefault(locale2)
locale3 = Locale.GERMAN
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test4986', 'FAILING', result)

# Test 7159
# --- translated method: test7159 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1)
boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar()
simpleTimeZone0 =  SimpleTimeZone(3, "Xk;-(FT.[A7Rg4Sk")
locale0 = Locale.CHINA
locale1 =  Locale("Xk;-(FT.[A7Rg4Sk")
locale2 = Locale.KOREA
string0 = locale1.getScript()
stringArray0 = Locale.getISOLanguages()
Locale.setDefault(locale0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 1)
__record_result__('test7159', 'FAILING', result)

# Test 4457
# --- translated method: test4457 ---
locale0 = Locale.ENGLISH
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, locale0)
fastDateFormat1 = FastDateFormat.getDateInstance(1)
stringArray0 = Locale.getISOLanguages()
locale1 = Locale(">")
string0 = locale0.getDisplayVariant(locale1)
locale2 = Locale.ROOT
string1 = locale2.getDisplayVariant(locale0)
Locale.setDefault(locale2)
locale3 = Locale.US
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test4457', 'FAILING', result)

# Test 4200
# --- translated method: test4200 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0)
timeZone0 = TimeZone.getTimeZone("org.apache.commons.lang.time.FastDateFormat$TimeZoneNameRule")
boolean0 = timeZone0.observesDaylightTime()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test4200', 'FAILING', result)

# Test 6707
# --- translated method: test6707 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1)
locale0 = Locale.ITALY
locale1 = Locale.FRENCH
fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 1, locale1)
locale2 = Locale.CANADA
set0 = locale0.getUnicodeLocaleAttributes()
linkedList0 = LinkedList()
set1 = Calendar.getAvailableCalendarTypes()
stringArray0 = Locale.getISOCountries()
stringArray1 = Locale.getISOCountries()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 3)
__record_result__('test6707', 'FAILING', result)

# Test 6247
# --- translated method: test6247 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1)
locale0 = Locale.ITALY
locale1 = Locale.FRENCH
fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 1, locale1)
locale2 = Locale.FRENCH
set0 = locale0.getUnicodeLocaleAttributes()
linkedList0 = LinkedList()
set1 = Calendar.getAvailableCalendarTypes()
stringArray0 = Locale.getISOCountries()
stringArray1 = Locale.getISOCountries()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 3)
__record_result__('test6247', 'FAILING', result)

# Test 6648
# --- translated method: test6648 ---
fastDateFormat0 = FastDateFormat.getDateInstance(0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 3)
__record_result__('test6648', 'FAILING', result)

# Test 7398
# --- translated method: test7398 ---
fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1)
locale0 = Locale.ITALY
locale1 = Locale.FRENCH
fastDateFormat1 = FastDateFormat.getDateTimeInstance(1, 1, locale1)
locale2 = Locale.FRENCH
set0 = locale0.getUnicodeLocaleAttributes()
linkedList0 = LinkedList()
set1 = Calendar.getAvailableCalendarTypes()
stringArray0 = Locale.getISOCountries()
stringArray1 = Locale.getISOCountries()
string0 = fastDateFormat0.toString()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 3)
__record_result__('test7398', 'FAILING', result)

# Test 230
# --- translated method: test230 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test230', 'FAILING', result)

# Test 113
# --- translated method: test113 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 1)
__record_result__('test113', 'FAILING', result)

# Test 82
# --- translated method: test82 ---
int0 = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test82', 'FAILING', result)

# Test 14
# --- translated method: test14 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test14', 'FAILING', result)

# Test 2769
# --- translated method: test2769 ---
locale0 = Locale.FRANCE
fastDateFormat0 = FastDateFormat.getInstance("", JObject(None, JClass("java.util.TimeZone")), locale0)
Locale.setDefault(locale0)
string0 = locale0.getDisplayName()
mockGregorianCalendar0 = GregorianCalendar()
locale1 = Locale.TRADITIONAL_CHINESE
string1 = locale1.getScript()
fastDateFormat1 = FastDateFormat.getInstance("", JObject(None, JClass("java.util.TimeZone")), locale1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 3)
__record_result__('test2769', 'FAILING', result)

# Test 1767
# --- translated method: test1767 ---
int0 = 0
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test1767', 'FAILING', result)

# Test 487
# --- translated method: test487 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test487', 'FAILING', result)

# Test 4259
# --- translated method: test4259 ---
locale0 = Locale.ITALY
Locale.setDefault(locale0)
string0 = locale0.getDisplayCountry()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 1)
__record_result__('test4259', 'FAILING', result)

# Test 3843
# --- translated method: test3843 ---
locale0 = Locale.CANADA_FRENCH
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)
zoneId0 = ZoneId.systemDefault()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test3843', 'FAILING', result)

# Test 3594
# --- translated method: test3594 ---
locale0 = Locale.CHINESE
fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0)
zoneId0 = ZoneId.systemDefault()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_getDateInstance(FastDateFormat, 0)
__record_result__('test3594', 'FAILING', result)
