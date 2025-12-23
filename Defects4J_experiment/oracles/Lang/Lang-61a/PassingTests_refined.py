import os, glob, jpype, jpype.imports

# --------- JVM + CLASSPATH SETUP ----------
BUNDLE = r"Defects4J\Lang-61b-bundle"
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
from java.nio import CharBuffer
# Source: D:\Masterthesis\evorepair_extracted_tests_out1\Lang_61a\FailingTests.java

from java.io import File
from java.io import Reader
from java.io import Writer
from java.lang import Boolean
from java.lang import Byte
from java.lang import Character
from java.lang import Comparable
from java.lang import Double
from java.lang import Float
from java.lang import Integer
from java.lang import Long
from java.lang import Math
from java.lang import Number
from java.lang import Object
from java.lang import Short
from java.lang import String
from java.lang import System
from java.net import URL
from java.nio import Buffer

from java.text import DateFormat
from java.text import SimpleDateFormat
from java.time import Clock
from java.time import Instant
from java.time import LocalDate
from java.time import ZoneId
from java.time import ZonedDateTime
from java.time.chrono import HijrahDate
from java.time.chrono import MinguoDate
from java.util import ArrayList
from java.util import Calendar
from java.util import Collection
from java.util import Collections
from java.util import Comparator
from java.util import Date
from java.util import GregorianCalendar
from java.util import HashMap
from java.util import HashSet
from java.util import Iterator
from java.util import LinkedList
from java.util import List
from java.util import ListIterator
from java.util import Map
from java.util import Random
from java.util import Set
from java.util import SimpleTimeZone
from java.util import Stack
from java.util import TimeZone
from java.util.function import Consumer
from java.util.stream import IntStream
from org.apache.commons.lang.text import StrBuilder
from org.apache.commons.lang.text import StrMatcher
from org.apache.commons.lang.text import StrTokenizer
from org.apache.commons.lang.text import StrMatcher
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
StrBuilderClass = JClass("org.apache.commons.lang.text.StrBuilder")

__record_result__('testunknown', 'PASSING', '__no_mut_call_found__')
# Test 4489
# --- translated method: test4489 ---
strBuilder0 = StrBuilder(JObject(None, JClass("java.lang.String")))
result = oracle_deleteAll(strBuilder0, None)
__record_result__('test4489', 'PASSING', result)

# Test 4705
# --- translated method: test4705 ---
strBuilder0 = StrBuilder("iE/)'sE1XUSC>2[x/d")
result = oracle_deleteAll(strBuilder0, "iE/)'sE1XUSC>2[x/d")
__record_result__('test4705', 'PASSING', result)

# Test 5200
# --- translated method: test5200 ---
strBuilder0 = StrBuilder("iE/)'sE1XUSC>2[x/d")
result = oracle_deleteAll(strBuilder0, "iE/)'sE1XUSC>2[x/d")
__record_result__('test5200', 'PASSING', result)

# Test 238
# --- translated method: test238 ---
string0 = "iE/)'sE1XUSC>2[x/d"
strBuilder0 = StrBuilder("iE/)'sE1XUSC>2[x/d")
result = oracle_deleteAll(strBuilder0, "iE/)'sE1XUSC>2[x/d")
__record_result__('test238', 'PASSING', result)

# Test 70
# --- translated method: test70 ---
strBuilder0 = StrBuilder(JObject(None, JClass("java.lang.String")))
int0 = 0
result = oracle_deleteAll(strBuilder0, "iE/)'sE1XUSC>2[x/d")
__record_result__('test70', 'PASSING', result)

# Test 9192
# --- translated method: test9192 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.deleteFirst(JObject(None, JClass("java.lang.String")))
strBuilder2 = strBuilder1.append(JObject(None, JClass("java.lang.String")))
result = oracle_deleteAll(strBuilder0, "org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
__record_result__('test9192', 'PASSING', result)

# Test 9828
# --- translated method: test9828 ---
strBuilder0 = StrBuilder()
strBuilder1 = StrBuilder((-4910))
strBuilder2 = strBuilder1.appendNewLine()
strBuilder3 = strBuilder2.replaceAll("length must be valid", "")
strBuilder5 = strBuilder2.ensureCapacity((-4532))
string0 = strBuilder0.leftString((-3519))
strBuilder6 = strBuilder5.append(JInt(1))
int0 = strBuilder5.indexOf("", (-4532))
strBuilder7 = StrBuilder()
result = oracle_deleteAll(strBuilder7, "@&[8sD#oC`V")
__record_result__('test9828', 'PASSING', result)

# Test 9401
# --- translated method: test9401 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.deleteFirst(JObject(None, JClass("java.lang.String")))
object0 = Object()
object1 = Object()
int0 = strBuilder1.indexOf("", (-472))
result = oracle_deleteAll(strBuilder1, None)
__record_result__('test9401', 'PASSING', result)

# Test 10
# --- translated method: test10 ---
strBuilder0 = StrBuilder("Irix")
string0 = strBuilder0.toString()
strMatcher0 = StrMatcher.tabMatcher()
int0 = strBuilder0.indexOf(strMatcher0, 1187)
strBuilder1 = strBuilder0.trim()
strBuilder2 = strBuilder1.replaceFirst(strMatcher0, "Irix")
int1 = 0
result = oracle_deleteAll(strBuilder1, "Irix")
__record_result__('test10', 'PASSING', result)

# Test 10
# --- translated method: test10 ---
strBuilder0 = StrBuilder("Irix")
string0 = strBuilder0.toString()
strMatcher0 = StrMatcher.tabMatcher()
int0 = strBuilder0.indexOf(strMatcher0, 1187)
strBuilder1 = strBuilder0.trim()
strBuilder2 = strBuilder1.replaceFirst(strMatcher0, "Irix")
int1 = 0
result = oracle_deleteAll(strBuilder1, "Irix")
__record_result__('test10', 'PASSING', result)

# Test 6791
# --- translated method: test6791 ---
strBuilder0 = StrBuilder("`FYUqIi3cPu2")
result = oracle_deleteAll(strBuilder0, "")
__record_result__('test6791', 'PASSING', result)

# Test 6471
# --- translated method: test6471 ---
strBuilder0 = StrBuilder("`FYUqIi3cPu2")
string0 = "Invalid length: "
result = oracle_deleteAll(strBuilder0, "Invalid length: ")
__record_result__('test6471', 'PASSING', result)

# Test 6596
# --- translated method: test6596 ---
strBuilder0 = StrBuilder("#H Y>@Ok;j8GQQ9")
strBuilder1 = strBuilder0.replaceAll("2X`#}o5JuoOFr_np9", "./f:bt|D:")
strBuilder_StrBuilderWriter0 = strBuilder0.asWriter()
strBuilder2 = StrBuilder(301)
result = oracle_deleteAll(strBuilder0, "#H Y>@Ok;j8GQQ9")
__record_result__('test6596', 'PASSING', result)

# Test 6416
# --- translated method: test6416 ---
strBuilder0 = StrBuilder()
result = oracle_deleteAll(strBuilder0, "1'OQ-ErL6qQq;9")
__record_result__('test6416', 'PASSING', result)

# Test 2330
# --- translated method: test2330 ---
strBuilder0 = StrBuilder("`FYUqIi3cPu2")
strBuilder1 = strBuilder0.deleteAll("1'OQ-ErL6qQq;9")
result = oracle_deleteAll(strBuilder1, "2g<o b<*^_Y")
__record_result__('test2330', 'PASSING', result)

# Test 905
# --- translated method: test905 ---
string0 = "os.arch"
strBuilder0 = StrBuilder("os.arch")
result = oracle_deleteAll(strBuilder0, "B#F@X%f")
__record_result__('test905', 'PASSING', result)

# Test 100
# --- translated method: test100 ---
string0 = "os.arch"
strBuilder0 = StrBuilder("os.arch")
result = oracle_deleteAll(strBuilder0, "org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
__record_result__('test100', 'PASSING', result)

# Test 78
# --- translated method: test78 ---
strBuilder0 = StrBuilder(305)
strBuilder1 = strBuilder0.appendNull()
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder2 = strBuilder0.deleteAll("")
string0 = strBuilder0.getNewLineText()
result = oracle_deleteAll(strBuilder2, '4')
__record_result__('test78', 'PASSING', result)

# Test 905
# --- translated method: test905 ---
string0 = "os.arch"
strBuilder0 = StrBuilder("os.arch")
result = oracle_deleteAll(strBuilder0, "B#F@X%f")
__record_result__('test905', 'PASSING', result)

# Test 100
# --- translated method: test100 ---
string0 = "os.arch"
strBuilder0 = StrBuilder("os.arch")
result = oracle_deleteAll(strBuilder0, "org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
__record_result__('test100', 'PASSING', result)

# Test 8132
# --- translated method: test8132 ---
strBuilder0 = StrBuilder("<Zn&w~T@h^0wOZ+&R(=")
strBuilder1 = StrBuilder("<Zn&w~T@h^0wOZ+&R(=")
result = oracle_deleteAll(strBuilder0, None)
__record_result__('test8132', 'PASSING', result)

# Test 6528
# --- translated method: test6528 ---
strBuilder0 = StrBuilder("<Zn&w~T@h^0wOZ+&R(=")
strBuilder_StrBuilderWriter0 = strBuilder0.asWriter()
strBuilder1 = strBuilder0.trim()
strBuilder2 = strBuilder0.appendNewLine()
strBuilder3 = strBuilder2.append(strBuilder0)
strBuilder4 = strBuilder1.replaceFirst("b", "org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
stringBuffer0 = StringBuffer("length must be valid")
stringBuffer1 = StringBuffer("")
result = oracle_deleteAll(strBuilder0, None)
__record_result__('test6528', 'PASSING', result)

# Test 3285
# --- translated method: test3285 ---
strBuilder0 = StrBuilder("<Zn&w~T@h^0wOZ+&R(=")
strBuilder_StrBuilderWriter0 = strBuilder0.asWriter()
strBuilder1 = strBuilder0.trim()
strBuilder2 = strBuilder0.appendNewLine()
strBuilder3 = strBuilder2.append(strBuilder0)
strBuilder4 = strBuilder1.replaceFirst("b", "org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
stringBuffer0 = StringBuffer("length must be valid")
stringBuffer1 = StringBuffer("")
result = oracle_deleteAll(strBuilder0, None)
__record_result__('test3285', 'PASSING', result)

# Test 2358
# --- translated method: test2358 ---
strBuilder0 = StrBuilder("<Zn&w~T@h^0wOZ+&R(=")
strBuilder_StrBuilderWriter0 = strBuilder0.asWriter()
strBuilder1 = strBuilder0.trim()
strBuilder2 = strBuilder0.appendNewLine()
strBuilder3 = strBuilder2.append(strBuilder0)
strBuilder4 = strBuilder1.replaceFirst("b", "org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
stringBuffer0 = StringBuffer("length must be valid")
stringBuffer1 = StringBuffer("")
result = oracle_deleteAll(strBuilder0, None)
__record_result__('test2358', 'PASSING', result)

# Test 11234
# --- translated method: test11234 ---
strBuilder0 = StrBuilder("user.language")
strBuilder1 = strBuilder0.append(JInt(5))
strBuilder2 = strBuilder1.replaceAll("user.language", ":N ;.|E/#v2")
result = oracle_deleteAll(strBuilder2, "")
__record_result__('test11234', 'PASSING', result)

# Test 996
# --- translated method: test996 ---
strBuilder0 = StrBuilder(661)
linkedList0 = LinkedList()
strBuilder1 = strBuilder0.appendWithSeparators(JObject(linkedList0, JClass("java.util.Collection")), "")
strMatcher0 = StrMatcher.doubleQuoteMatcher()
charArray0 = JArray(JChar)(5)
charArray0[0] = 'q'
charArray0[1] = '&'
charArray0[2] = '_'
charArray0[3] = '&'
charArray0[4] = '_'
strMatcher1 = StrMatcher.charSetMatcher(charArray0)
boolean0 = strBuilder1.contains(strMatcher1)
strBuilder2 = strBuilder0.setNewLineText("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
strBuilder3 = strBuilder1.append(JInt(1118))
result = oracle_deleteAll(strBuilder3, "kCV=yCR~H[[14N@")
__record_result__('test996', 'PASSING', result)

# Test 10255
# --- translated method: test10255 ---
strBuilder0 = StrBuilder("wv.ghb3")
strBuilder1 = strBuilder0.append(JFloat(0.0))
strBuilder2 = strBuilder0.append(JFloat(0.0))
strBuilder3 = strBuilder0.deleteFirst("wv.ghb3")
result = oracle_deleteAll(strBuilder3, "startIndex must be valid")
__record_result__('test10255', 'PASSING', result)

# Test 6183
# --- translated method: test6183 ---
strBuilder0 = StrBuilder("awt.toolkit")
strBuilder1 = strBuilder0.append("awt.toolkit")
strBuilder2 = strBuilder0.deleteFirst('L')
strMatcher0 = StrMatcher.noneMatcher()
strBuilder3 = strBuilder2.insert(0, JObject("awt.toolkit", String))
strBuilder4 = strBuilder2.append(0.0)
boolean0 = strBuilder2.contains(strMatcher0)
strBuilder5 = strBuilder0.replaceAll("awt.toolkit", "awt.toolkit")
strBuilder6 = StrBuilder("awt.toolkit")
charArray0 = strBuilder6.toCharArray()
strBuilder7 = strBuilder0.deleteAll(">JO.&sv|=")
strBuilder8 = strBuilder0.append('L')
strBuilder10 = strBuilder3.appendNewLine()
strBuilder11 = strBuilder10.reverse()
string0 = strBuilder11.rightString(0)
strBuilder12 = strBuilder6.deleteFirst("awt.toolkit")
result = oracle_deleteAll(strBuilder12, "awt.toolkit")
__record_result__('test6183', 'PASSING', result)

# Test 5191
# --- translated method: test5191 ---
strBuilder0 = StrBuilder("awt.toolkit")
strBuilder1 = strBuilder0.append("awt.toolkit")
strBuilder2 = strBuilder0.deleteFirst('L')
strMatcher0 = StrMatcher.noneMatcher()
strBuilder3 = strBuilder2.insert(0, JObject("awt.toolkit", String))
strBuilder4 = strBuilder2.append(0.0)
boolean0 = strBuilder2.contains(strMatcher0)
strBuilder5 = strBuilder0.replaceAll("Invalid offset: ", "awt.toolkit")
strBuilder6 = StrBuilder("Invalid offset: ")
charArray0 = strBuilder6.toCharArray()
strBuilder7 = strBuilder0.append('L')
strBuilder9 = strBuilder3.appendNewLine()
strBuilder10 = strBuilder9.reverse()
string0 = strBuilder10.rightString(0)
strBuilder11 = strBuilder6.deleteFirst("Invalid offset: ")
result = oracle_deleteAll(strBuilder11, "awt.toolkit")
__record_result__('test5191', 'PASSING', result)

# Test 3658
# --- translated method: test3658 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
int0 = strBuilder0.indexOf("org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
charArray0 = strBuilder0.toCharArray()
strBuilder2 = strBuilder0.append('5')
strBuilder3 = strBuilder2.appendNewLine()
strBuilder4 = strBuilder2.reverse()
strBuilder5 = strBuilder4.deleteFirst("x")
result = oracle_deleteAll(strBuilder2, "org.apache.commons.lang.text.StrBuilder$StrBuilderWriter")
__record_result__('test3658', 'PASSING', result)

# Test 3144
# --- translated method: test3144 ---
strBuilder0 = StrBuilder()
result = oracle_deleteAll(strBuilder0, None)
__record_result__('test3144', 'PASSING', result)

# Test 7413
# --- translated method: test7413 ---
strBuilder0 = StrBuilder("4.0")
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
strBuilder1 = StrBuilder("4.0")
strBuilder2 = strBuilder0.replaceAll("-Q>XoCSY3'H$7HNww#'", "org.apache.commons.lang.text.StrBuilder")
strBuilder3 = strBuilder1.trim()
strBuilder_StrBuilderWriter0 = strBuilder0.asWriter()
charArray0 = JArray(JChar)(3)
charArray0[1] = 'W'
charArray0[2] = 'u'
charArray1 = strBuilder2.toCharArray(0, 0)
strBuilder5 = strBuilder2.insert(0, charArray0)
strBuilder6 = strBuilder2.deleteFirst("lI'9")
result = oracle_deleteAll(strBuilder0, "user.dir")
__record_result__('test7413', 'PASSING', result)

# Test 7299
# --- translated method: test7299 ---
strBuilder0 = StrBuilder("4.0")
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
strBuilder1 = StrBuilder("4.0")
strBuilder2 = strBuilder1.deleteAll("lI'9")
strBuilder3 = StrBuilder(0)
string0 = "-Q>XoCSY3'H$7HNww#'"
strBuilder4 = strBuilder3.replaceAll("-Q>XoCSY3'H$7HNww#'", "org.apache.commons.lang.text.StrBuilder")
strBuilder5 = strBuilder3.trim()
strBuilder_StrBuilderWriter0 = strBuilder0.asWriter()
charArray0 = JArray(JChar)(3)
charArray0[0] = 'R'
charArray0[1] = 'W'
charArray0[2] = 'u'
strBuilder6 = strBuilder4.insert(0, charArray0)
strBuilder7 = strBuilder4.deleteFirst("lI'9")
result = oracle_deleteAll(strBuilder0, "user.dir")
__record_result__('test7299', 'PASSING', result)

# Test 7279
# --- translated method: test7279 ---
strBuilder0 = StrBuilder("SeO<;gZ{A8aw28\"xw")
int0 = strBuilder0.indexOf("SeO<;gZ{A8aw28\"xw")
string0 = None
int1 = strBuilder0.indexOf(JObject(None, JClass("java.lang.String")))
strBuilder1 = strBuilder0.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder2 = strBuilder1.deleteAll("")
strBuilder3 = StrBuilder((-1))
strBuilder4 = StrBuilder(" 7\"982T?")
strBuilder5 = strBuilder4.append(JDouble((-1)))
strBuilder_StrBuilderWriter0 = strBuilder4.asWriter()
charArray0 = JArray(JChar)(6)
charArray0[0] = 'w'
charArray0[1] = 'K'
strBuilder6 = StrBuilder(JObject(None, JClass("java.lang.String")))
strBuilder7 = strBuilder6.deleteFirst("3J`&/r}PY")
result = oracle_deleteAll(strBuilder1, "user.dir")
__record_result__('test7279', 'PASSING', result)

# Test 6732
# --- translated method: test6732 ---
strBuilder0 = StrBuilder("4.0")
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
strBuilder1 = StrBuilder("4.0")
strBuilder2 = strBuilder1.deleteAll("lI'9")
strBuilder3 = StrBuilder(0)
strBuilder4 = strBuilder3.replaceAll("-Q>XoCSY3'H$7HNww#'", "org.apache.commons.lang.text.StrBuilder")
strBuilder5 = strBuilder3.trim()
strBuilder_StrBuilderWriter0 = strBuilder0.asWriter()
charArray0 = JArray(JChar)(3)
charArray0[0] = 'R'
charArray0[1] = 'W'
charArray0[2] = 'u'
strBuilder6 = strBuilder4.insert(0, charArray0)
strBuilder7 = strBuilder4.deleteFirst("lI'9")
result = oracle_deleteAll(strBuilder0, "user.dir")
__record_result__('test6732', 'PASSING', result)

# Test 3521
# --- translated method: test3521 ---
strBuilder0 = StrBuilder("user.timezone")
strBuilder1 = strBuilder0.deleteAll("org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
strBuilder2 = strBuilder1.insert(0, JObject("/nd)Ppf.%0W^'X~u", String))
result = oracle_deleteAll(strBuilder2, "")
__record_result__('test3521', 'PASSING', result)

# Test 1319
# --- translated method: test1319 ---
strBuilder0 = StrBuilder("java.specification.name")
strBuilder1 = strBuilder0.replaceAll("java.specification.name", "java.specification.name")
strBuilder2 = StrBuilder('`')
strMatcher_TrimMatcher0 = StrMatcher.trimMatcher()
strMatcher_StringMatcher0 = StrMatcher.stringMatcher("java.specification.name")
boolean0 = strBuilder2.contains(JObject(strMatcher_StringMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")))
result = oracle_deleteAll(strBuilder2, "java.specification.name")
__record_result__('test1319', 'PASSING', result)

# Test 6966
# --- translated method: test6966 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.asReader()
strBuilder_StrBuilderReader1 = strBuilder0.asReader()
int0 = JInt(32)
result = oracle_deleteAll(strBuilder1, "")
__record_result__('test6966', 'PASSING', result)

# Test 6739
# --- translated method: test6739 ---
strBuilder0 = StrBuilder("org.apache.ommons.lang.text.StrTokeizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.asReader()
int0 = 32
result = oracle_deleteAll(strBuilder1, "")
__record_result__('test6739', 'PASSING', result)

# Test 6563
# --- translated method: test6563 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.asReader()
int0 = 32
strBuilder2 = strBuilder1.deleteAll("")
charArray0 = JArray(JChar)(6)
charArray0[0] = '('
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
strBuilder3 = StrBuilder((-977))
strBuilder4 = strBuilder0.append(JInt(43))
result = oracle_deleteAll(strBuilder3, "")
__record_result__('test6563', 'PASSING', result)

# Test 914
# --- translated method: test914 ---
strBuilder0 = StrBuilder((-1990))
char0 = 'A'
char1 = 'y'
result = oracle_deleteAll(strBuilder0, "length must be valid")
__record_result__('test914', 'PASSING', result)

# Test 338
# --- translated method: test338 ---
strBuilder0 = StrBuilder()
strMatcher0 = StrMatcher.spaceMatcher()
boolean0 = strBuilder0.contains(strMatcher0)
strMatcher1 = StrMatcher.charSetMatcher("")
strBuilder1 = strBuilder0.deleteAll('K')
strBuilder2 = strBuilder1.deleteFirst(strMatcher0)
strBuilder3 = strBuilder0.append("0")
strBuilder4 = strBuilder3.append(strBuilder0, 0, 0)
result = oracle_deleteAll(strBuilder0, "line.separator")
__record_result__('test338', 'PASSING', result)

# Test 2559
# --- translated method: test2559 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.asReader()
int0 = 32
strBuilder2 = strBuilder1.deleteAll("")
result = oracle_deleteAll(strBuilder0, "user.region")
__record_result__('test2559', 'PASSING', result)

# Test 1934
# --- translated method: test1934 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.asReader()
int0 = 32
strBuilder2 = strBuilder1.deleteAll("")
strBuilder3 = StrBuilder(2458)
strBuilder4 = strBuilder1.append("-2364")
result = oracle_deleteAll(strBuilder2, "', has a length less than 2")
__record_result__('test1934', 'PASSING', result)

# Test 1883
# --- translated method: test1883 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
strBuilder_StrBuilderReader0 = strBuilder0.asReader()
int0 = 32
strBuilder2 = strBuilder1.deleteAll("")
int1 = strBuilder_StrBuilderReader0.read()
strBuilder3 = strBuilder1.deleteAll("s[5")
result = oracle_deleteAll(strBuilder3, None)
__record_result__('test1883', 'PASSING', result)

# Test 2491
# --- translated method: test2491 ---
strBuilder0 = StrBuilder("`F")
stringBuffer0 = strBuilder0.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.asReader()
int0 = 32
strBuilder1 = strBuilder0.deleteAll("`F")
strBuilder2 = StrBuilder(32)
strBuilder3 = strBuilder0.append("32")
result = oracle_deleteAll(strBuilder1, "`F")
__record_result__('test2491', 'PASSING', result)

# Test 2403
# --- translated method: test2403 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder2 = StrBuilder(20)
strBuilder_StrBuilderTokenizer0 = strBuilder2.asTokenizer()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher()
strBuilder3 = strBuilder2.replaceFirst(strMatcher0, "")
result = oracle_deleteAll(strBuilder2, "~4}V{]")
__record_result__('test2403', 'PASSING', result)

# Test 358
# --- translated method: test358 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
strBuilder_StrBuilderReader0 = strBuilder0.asReader()
strBuilder_StrBuilderReader1 = strBuilder0.asReader()
int0 = 32
result = oracle_deleteAll(strBuilder1, "")
__record_result__('test358', 'PASSING', result)

# Test 2439
# --- translated method: test2439 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
strBuilder_StrBuilderReader0 = strBuilder0.asReader()
int0 = 32
strBuilder2 = strBuilder1.deleteAll("")
int1 = strBuilder_StrBuilderReader0.read()
strBuilder3 = strBuilder1.deleteAll("j")
result = oracle_deleteAll(strBuilder3, None)
__record_result__('test2439', 'PASSING', result)

# Test 1470
# --- translated method: test1470 ---
strBuilder0 = StrBuilder("org.apache.ommons.lang.text.StrTokeizer")
strBuilder1 = strBuilder0.deleteAll("^]9o")
string0 = "org.apache.commons.lang.text.StrBuilder"
strBuilder2 = strBuilder1.deleteFirst("org.apache.commons.lang.text.StrBuilder")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder2.asReader()
int0 = 32
result = oracle_deleteAll(strBuilder0, "RrSO")
__record_result__('test1470', 'PASSING', result)

# Test 1155
# --- translated method: test1155 ---
strBuilder0 = StrBuilder("org.apache.ommons.lang.text.StrTokeizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
int0 = strBuilder1.indexOf("pHKe ")
strBuilder2 = strBuilder1.reverse()
writer0 = strBuilder1.asWriter()
strBuilder3 = strBuilder1.append('^')
strMatcher0 = StrMatcher.quoteMatcher()
strBuilder4 = strBuilder2.deleteAll(strMatcher0)
strBuilder5 = strBuilder3.minimizeCapacity()
strBuilder6 = strBuilder3.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder7 = strBuilder2.replaceAll("pHKe ", "pHKe ")
result = oracle_deleteAll(strBuilder6, 't')
__record_result__('test1155', 'PASSING', result)

# Test 711
# --- translated method: test711 ---
strBuilder0 = StrBuilder("`6 ")
stringBuffer0 = strBuilder0.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.asReader()
int0 = 32
strBuilder1 = strBuilder0.deleteAll("`6 ")
strBuilder2 = StrBuilder(32)
strBuilder3 = strBuilder0.append("32")
result = oracle_deleteAll(strBuilder1, "user.region")
__record_result__('test711', 'PASSING', result)

# Test 698
# --- translated method: test698 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.asReader()
int0 = 32
result = oracle_deleteAll(strBuilder1, "")
__record_result__('test698', 'PASSING', result)

# Test 9
# --- translated method: test9 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.asReader()
int0 = 32
strBuilder2 = strBuilder1.deleteAll("")
charArray0 = JArray(JChar)(6)
charArray0[0] = '('
charArray0[1] = '('
charArray0[2] = '('
charArray0[3] = '('
strBuilder3 = StrBuilder((-977))
strBuilder4 = strBuilder0.append(JInt(43))
result = oracle_deleteAll(strBuilder3, "")
__record_result__('test9', 'PASSING', result)

# Test 6
# --- translated method: test6 ---
strBuilder0 = StrBuilder("org.apache.ommons.lang.text.StrTokeizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.asReader()
int0 = 32
result = oracle_deleteAll(strBuilder1, "")
__record_result__('test6', 'PASSING', result)

# Test 3
# --- translated method: test3 ---
strBuilder0 = StrBuilder("org.apache.commons.lang.text.StrTokenizer")
strBuilder1 = strBuilder0.deleteAll("length must be valid")
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder_StrBuilderReader0 = strBuilder0.asReader()
strBuilder_StrBuilderReader1 = strBuilder0.asReader()
int0 = 32
result = oracle_deleteAll(strBuilder1, "")
__record_result__('test3', 'PASSING', result)

# Test 4056
# --- translated method: test4056 ---
strBuilder0 = StrBuilder("java.awt.fonts")
strBuilder1 = StrBuilder()
strBuilder2 = StrBuilder("java.awt.fonts")
strBuilder3 = strBuilder2.append(JInt(102))
strBuilder4 = strBuilder2.replaceAll("java.awt.fonts", "java.awt.fonts")
reader0 = strBuilder0.asReader()
boolean0 = strBuilder0.contains("java.awt.fonts")
strMatcher_CharMatcher0 = StrMatcher.charMatcher('7')
strBuilder5 = StrBuilder()
strBuilder6 = strBuilder5.replaceAll(JObject(strMatcher_CharMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "[hZ7+mh\u0004K")
result = oracle_deleteAll(strBuilder0, "java.awt.fonts")
__record_result__('test4056', 'PASSING', result)

# Test 3858
# --- translated method: test3858 ---
strBuilder0 = StrBuilder("java.awt.fonts")
strBuilder1 = StrBuilder()
strBuilder2 = StrBuilder("java.awt.fonts")
strBuilder3 = strBuilder2.replaceAll("java.awt.fonts", "java.awt.fonts")
reader0 = strBuilder0.asReader()
boolean0 = strBuilder0.contains("java.awt.fonts")
strMatcher_CharMatcher0 = StrMatcher.charMatcher('7')
string0 = "_6TGb/zm0P~Hw"
strBuilder4 = StrBuilder()
strBuilder5 = strBuilder4.replaceAll(JObject(strMatcher_CharMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "[hZ7+mh\u0004K")
result = oracle_deleteAll(strBuilder0, "java.awt.fonts")
__record_result__('test3858', 'PASSING', result)

# Test 3844
# --- translated method: test3844 ---
strBuilder0 = StrBuilder("javaawt.fonts")
strBuilder1 = strBuilder0.replaceAll("javaawt.fonts", "java.vm.specification.vendor")
reader0 = strBuilder1.asReader()
strBuilder2 = StrBuilder()
string0 = "BV@D_32"
boolean0 = strBuilder2.contains("BV@D_32")
strMatcher_CharMatcher0 = StrMatcher.charMatcher('7')
strTokenizer0 = StrTokenizer.getTSVInstance(JObject(None, JArray(JChar)))
strTokenizer1 = StrTokenizer.getCSVInstance("ptefPg-`hzxWRDX")
strBuilder3 = strBuilder0.appendWithSeparators(JObject(strTokenizer1, JClass("java.util.Iterator")), "mMg*u9I~NPU%Fu;n\"t`")
strBuilder4 = strBuilder3.appendNewLine()
strBuilder5 = StrBuilder()
strBuilder6 = strBuilder2.replaceAll(JObject(strMatcher_CharMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "")
result = oracle_deleteAll(strBuilder2, "BV@D_32")
__record_result__('test3844', 'PASSING', result)

# Test 3733
# --- translated method: test3733 ---
strBuilder0 = StrBuilder("java.awt.fonts")
strBuilder1 = StrBuilder()
strBuilder2 = StrBuilder("java.awt.fonts")
strBuilder3 = strBuilder2.replaceAll("java.awt.fonts", "java.awt.fonts")
reader0 = strBuilder0.asReader()
strBuilder4 = StrBuilder()
boolean0 = strBuilder4.contains("java.awt.fonts")
strMatcher_CharMatcher0 = StrMatcher.charMatcher('7')
strTokenizer0 = StrTokenizer.getTSVInstance(JObject(None, JArray(JChar)))
strBuilder5 = strBuilder3.appendWithSeparators(JObject(strTokenizer0, JClass("java.util.Iterator")), "_6TGb/zm0P~Hw")
strBuilder6 = StrBuilder()
strBuilder7 = strBuilder6.replaceAll(JObject(strMatcher_CharMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "[hZ7+mh\u0004K")
result = oracle_deleteAll(strBuilder4, "java.awt.fonts")
__record_result__('test3733', 'PASSING', result)

# Test 2703
# --- translated method: test2703 ---
strBuilder0 = StrBuilder("java.awt.fonts")
strBuilder1 = StrBuilder()
strBuilder2 = StrBuilder("java.awt.fonts")
strBuilder3 = strBuilder2.replaceAll("java.awt.fonts", "java.awt.fonts")
reader0 = strBuilder0.asReader()
boolean0 = strBuilder0.contains("java.awt.fonts")
strMatcher_CharMatcher0 = StrMatcher.charMatcher('7')
strBuilder4 = StrBuilder()
strBuilder5 = strBuilder4.replaceAll(JObject(strMatcher_CharMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "[hZ7+mh\u0004K")
result = oracle_deleteAll(strBuilder0, "java.awt.fonts")
__record_result__('test2703', 'PASSING', result)

# Test 2499
# --- translated method: test2499 ---
strBuilder0 = StrBuilder("java.awt.fonts")
strBuilder1 = StrBuilder()
strBuilder2 = StrBuilder("java.awt.fonts")
strBuilder3 = strBuilder2.replaceAll("java.awt.fonts", "java.awt.fonts")
reader0 = strBuilder0.asReader()
strBuilder4 = StrBuilder()
boolean0 = strBuilder4.contains("java.awt.fonts")
strMatcher_CharMatcher0 = StrMatcher.charMatcher('7')
strTokenizer0 = StrTokenizer.getTSVInstance(JObject(None, JArray(JChar)))
strBuilder5 = strBuilder3.appendWithSeparators(JObject(strTokenizer0, JClass("java.util.Iterator")), "_6TGb/zm0P~Hw")
strBuilder6 = StrBuilder()
strBuilder7 = strBuilder6.replaceAll(JObject(strMatcher_CharMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "[hZ7+mh\u0004K")
result = oracle_deleteAll(strBuilder4, "java.awt.fonts")
__record_result__('test2499', 'PASSING', result)

# Test 576
# --- translated method: test576 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.minimizeCapacity()
strBuilder2 = strBuilder0.reverse()
int0 = 0
strBuilder_StrBuilderWriter0 = strBuilder0.asWriter()
strMatcher_StringMatcher0 = StrMatcher.stringMatcher("AKYmU\"c[i|bJ")
int1 = strBuilder1.indexOf(JObject(strMatcher_StringMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), 3)
result = oracle_deleteAll(strBuilder1, 'd')
__record_result__('test576', 'PASSING', result)

# Test 1151
# --- translated method: test1151 ---
strBuilder0 = StrBuilder(47)
string0 = strBuilder0.toString()
strBuilder1 = strBuilder0.append((JLong(-1)))
reader0 = strBuilder1.asReader()
result = oracle_deleteAll(strBuilder0, "startIndex must be valid")
__record_result__('test1151', 'PASSING', result)

# Test 1151
# --- translated method: test1151 ---
strBuilder0 = StrBuilder(47)
string0 = strBuilder0.toString()
strBuilder1 = strBuilder0.append((JLong(-1)))
reader0 = strBuilder1.asReader()
result = oracle_deleteAll(strBuilder0, "startIndex must be valid")
__record_result__('test1151', 'PASSING', result)

# Test 980
# --- translated method: test980 ---
strBuilder0 = StrBuilder(963)
boolean0 = strBuilder0.contains('e')
strBuilder1 = strBuilder0.replaceAll("org.apache.commons.lang.text.StrBuilder$StrBuilderWriter", "org.apache.commons.lang.text.StrBuilder$StrBuilderWriter")
strBuilder2 = strBuilder1.deleteAll("org.apache.commons.lang.text.StrBuilder$StrBuilderWriter")
objectArray0 = JArray(JClass("java.lang.Object"))(5)
strBuilder_StrBuilderTokenizer0 = strBuilder1.asTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.clone()
objectArray0[0] = object0
objectArray0[1] = JObject(strBuilder1, JClass("java.lang.Object"))
objectArray0[2] = JObject(strBuilder1, JClass("java.lang.Object"))
objectArray0[3] = JObject(strBuilder0, JClass("java.lang.Object"))
objectArray0[4] = JObject(strBuilder1, JClass("java.lang.Object"))
strBuilder3 = strBuilder0.appendWithSeparators(objectArray0, "")
int0 = strBuilder1.length()
strMatcher_StringMatcher0 = StrMatcher.stringMatcher("")
strBuilder4 = strBuilder3.appendWithSeparators(objectArray0, "j$JY-q")
result = oracle_deleteAll(strBuilder4, "C!RRn5")
__record_result__('test980', 'PASSING', result)

# Test 1006
# --- translated method: test1006 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", CharSequence))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]")
strBuilder3 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
result = oracle_deleteAll(strBuilder1, "StrTokenizer[not tokenized yet]")
__record_result__('test1006', 'PASSING', result)

# Test 1722
# --- translated method: test1722 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
result = oracle_deleteAll(strBuilder0, "F){LE[A\"n6/rU,_$s")
__record_result__('test1722', 'PASSING', result)

# Test 1593
# --- translated method: test1593 ---
strBuilder0 = StrBuilder(0)
strBuilder1 = strBuilder0.append(False)
strBuilder2 = strBuilder1.append(strBuilder0, 0, 0)
strBuilder3 = strBuilder0.replaceAll(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
char0 = strBuilder1.charAt(0)
strBuilder4 = strBuilder3.deleteFirst(JObject(None, JClass("java.lang.String")))
int0 = 13
strBuilder5 = strBuilder0.setLength(327)
strTokenizer0 = strBuilder1.asTokenizer()
result = oracle_deleteAll(strBuilder2, "7B=0")
__record_result__('test1593', 'PASSING', result)

# Test 1852
# --- translated method: test1852 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("#:LP", CharSequence))
strBuilder1 = strBuilder0.append(JInt(503))
strBuilder2 = strBuilder1.deleteAll("#:LP")
int0 = strBuilder2.length()
strBuilder3 = strBuilder0.appendWithSeparators(JObject(None, JArray(Object)), "")
result = oracle_deleteAll(strBuilder2, "?!`")
__record_result__('test1852', 'PASSING', result)

# Test 1659
# --- translated method: test1659 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setDelimiterString("StrTokenizer[not tokenized yet]")
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", CharSequence))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder1.deleteFirst("")
int0 = 862
strBuilder3 = strBuilder1.setLength(862)
strBuilder_StrBuilderTokenizer1 = strBuilder1.asTokenizer()
result = oracle_deleteAll(strBuilder3, "MNyIE)n]p&;bW}T")
__record_result__('test1659', 'PASSING', result)

# Test 1593
# --- translated method: test1593 ---
strBuilder0 = StrBuilder(0)
strBuilder1 = strBuilder0.append(False)
strBuilder2 = strBuilder1.append(strBuilder0, 0, 0)
strBuilder3 = strBuilder0.replaceAll(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
char0 = strBuilder1.charAt(0)
strBuilder4 = strBuilder3.deleteFirst(JObject(None, JClass("java.lang.String")))
int0 = 13
strBuilder5 = strBuilder0.setLength(327)
strTokenizer0 = strBuilder1.asTokenizer()
result = oracle_deleteAll(strBuilder2, "7B=0")
__record_result__('test1593', 'PASSING', result)

# Test 1852
# --- translated method: test1852 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("#:LP", CharSequence))
strBuilder1 = strBuilder0.append(JInt(503))
strBuilder2 = strBuilder1.deleteAll("#:LP")
int0 = strBuilder2.length()
strBuilder3 = strBuilder0.appendWithSeparators(JObject(None, JArray(Object)), "")
result = oracle_deleteAll(strBuilder2, "?!`")
__record_result__('test1852', 'PASSING', result)

# Test 1659
# --- translated method: test1659 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setDelimiterString("StrTokenizer[not tokenized yet]")
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", CharSequence))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder1.deleteFirst("")
int0 = 862
strBuilder3 = strBuilder1.setLength(862)
strBuilder_StrBuilderTokenizer1 = strBuilder1.asTokenizer()
result = oracle_deleteAll(strBuilder3, "MNyIE)n]p&;bW}T")
__record_result__('test1659', 'PASSING', result)

# Test 1245
# --- translated method: test1245 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", CharSequence))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
result = oracle_deleteAll(strBuilder1, "StrTokenizer[not tokenized yet]")
__record_result__('test1245', 'PASSING', result)

# Test 1120
# --- translated method: test1120 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("#:LP", CharSequence))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("@l<,cl_/inHcuq")
strBuilder3 = strBuilder0.setLength(13)
strTokenizer0 = strBuilder1.asTokenizer()
result = oracle_deleteAll(strBuilder0, "Bg056J")
__record_result__('test1120', 'PASSING', result)

# Test 1254
# --- translated method: test1254 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("#:LP", CharSequence))
strBuilder1 = strBuilder0.deleteFirst("@l<,cl_/inHcuq")
strBuilder2 = strBuilder0.setLength(13)
strTokenizer0 = strBuilder0.asTokenizer()
result = oracle_deleteAll(strBuilder0, "Bg056J")
__record_result__('test1254', 'PASSING', result)

# Test 1810
# --- translated method: test1810 ---
strBuilder0 = StrBuilder()
strBuilder1 = StrBuilder((-1377))
boolean0 = strBuilder1.contains('.')
strBuilder2 = strBuilder1.replaceAll("org.apache.commons.lang.text.StrBuilder$StrBuilderWriter", "/SfF1dMcU<z}zP[Se")
strBuilder3 = strBuilder2.deleteAll("J{")
int0 = strBuilder1.length()
strBuilder4 = strBuilder3.appendWithSeparators(JObject(None, JArray(Object)), "")
result = oracle_deleteAll(strBuilder0, "?!`")
__record_result__('test1810', 'PASSING', result)

# Test 967
# --- translated method: test967 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", CharSequence))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder1.deleteFirst("")
int0 = 862
strBuilder3 = strBuilder1.setLength(862)
strBuilder_StrBuilderTokenizer1 = strBuilder1.asTokenizer()
result = oracle_deleteAll(strBuilder3, "MNyIE)n]p&;bW}T")
__record_result__('test967', 'PASSING', result)

# Test 1945
# --- translated method: test1945 ---
strBuilder0 = StrBuilder(13)
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", CharSequence))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder1.deleteFirst("StrTokenizer[not tokenized yet]")
strBuilder3 = StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
strBuilder4 = strBuilder3.setLength(3996)
strBuilder_StrBuilderTokenizer1 = strBuilder2.asTokenizer()
result = oracle_deleteAll(strBuilder3, "4.1")
__record_result__('test1945', 'PASSING', result)

# Test 1160
# --- translated method: test1160 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("#:LP", CharSequence))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("@l<,cl_/inHcuq")
strBuilder3 = strBuilder0.setLength(13)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = strBuilder0.deleteAll("Bg056J")
string1 = strBuilder0.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder1.asWriter()
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
strBuilder5 = strBuilder3.appendWithSeparators(objectArray0, "A3tnTc*[|8!l1p3|")
result = oracle_deleteAll(strBuilder2, "A3tnTc*[|8!l1p3|")
__record_result__('test1160', 'PASSING', result)

# Test 681
# --- translated method: test681 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("#:LP", CharSequence))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("@l<,cl_/inHcuq")
strBuilder3 = strBuilder0.setLength(13)
strTokenizer0 = strBuilder1.asTokenizer()
result = oracle_deleteAll(strBuilder0, "Bg056J")
__record_result__('test681', 'PASSING', result)

# Test 618
# --- translated method: test618 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.deleteAll("y-Q*w5:D")
strBuilder2 = strBuilder1.append(JObject(strBuilder0, JClass("java.lang.Object")))
strBuilder3 = strBuilder0.replaceAll("Bg056J", "#:LP")
reader0 = strBuilder0.asReader()
strBuilder4 = strBuilder0.replaceAll("Bg056J", "end < start")
# strBuilder3.validateIndex(0)
strBuilder5 = strBuilder3.appendNewLine()
string0 = strBuilder3.rightString(0)
strBuilder6 = strBuilder1.replaceFirst("org.apache.commons.lang.text.StrBuilder", "3t@H4xv4UR[O65")
strBuilder_StrBuilderTokenizer0 = strBuilder1.asTokenizer()
objectArray0 = JArray(JClass("java.lang.Object"))(1)
objectArray0[0] = JObject("y-Q*w5:D", JClass("java.lang.Object"))
strBuilder7 = strBuilder6.appendWithSeparators(objectArray0, "7=b5n+gX%")
result = oracle_deleteAll(strBuilder4, "#:LP")
__record_result__('test618', 'PASSING', result)

# Test 250
# --- translated method: test250 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", CharSequence))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
result = oracle_deleteAll(strBuilder1, "StrTokenizer[not tokenized yet]")
__record_result__('test250', 'PASSING', result)

# Test 6
# --- translated method: test6_dup1 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", CharSequence))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]")
strBuilder3 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
result = oracle_deleteAll(strBuilder1, "StrTokenizer[not tokenized yet]")
__record_result__('test6', 'PASSING', result)

# Test 2007
# --- translated method: test2007 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", CharSequence))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder3 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]")
string1 = strBuilder0.getNewLineText()
strMatcher_StringMatcher0 = StrMatcher.stringMatcher("StrTokenizer[not tokenized yet]")
strBuilder4 = strBuilder2.setLength(3765)
result = oracle_deleteAll(strBuilder4, "OS/2")
__record_result__('test2007', 'PASSING', result)

# Test 2215
# --- translated method: test2215 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
strBuilder_StrBuilderTokenizer1 = strBuilder0.asTokenizer()
string0 = None
strBuilder1 = strBuilder0.deleteFirst(JObject(None, JClass("java.lang.String")))
int0 = 2133
strBuilder2 = strBuilder0.setLength(2133)
strBuilder3 = StrBuilder(2133)
result = oracle_deleteAll(strBuilder0, "java.vm.vendor")
__record_result__('test2215', 'PASSING', result)

# Test 513
# --- translated method: test513 ---
strBuilder0 = StrBuilder("oDXCOECz!&dv")
strBuilder1 = strBuilder0.append(False)
result = oracle_deleteAll(strBuilder0, "d/n&T;dlN~bM`S")
__record_result__('test513', 'PASSING', result)

# Test 1506
# --- translated method: test1506 ---
strBuilder0 = StrBuilder("oDXCOECz!&dv")
strBuilder1 = strBuilder0.append(False)
result = oracle_deleteAll(strBuilder0, "d/n&T;dlN~bM`S")
__record_result__('test1506', 'PASSING', result)

# Test 1940
# --- translated method: test1940 ---
strBuilder0 = StrBuilder("hx")
string0 = "23H"
strBuilder1 = strBuilder0.replaceFirst("r~iPo", "23H")
strBuilder2 = strBuilder0.deleteFirst("hx")
int0 = 8
strBuilder3 = strBuilder0.setLength(8)
strBuilder4 = StrBuilder()
strTokenizer0 = strBuilder4.asTokenizer()
result = oracle_deleteAll(strBuilder3, "hx")
__record_result__('test1940', 'PASSING', result)

# Test 1485
# --- translated method: test1485 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
strBuilder1 = strBuilder0.deleteFirst(JObject(None, JClass("java.lang.String")))
int0 = 3790
strBuilder2 = strBuilder0.setLength(3790)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder3 = StrBuilder(3790)
result = oracle_deleteAll(strBuilder3, None)
__record_result__('test1485', 'PASSING', result)

# Test 1434
# --- translated method: test1434 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strBuilder1 = strBuilder0.setLength(32)
strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW")
charArray0 = JArray(JChar)(0)
#strBuilder2.buffer = charArray0
#string1 = strBuilder2.midString((-1334), (-1334))
strBuilder_StrBuilderReader0 = strBuilder0.asReader()
result = oracle_deleteAll(strBuilder1, "]ED")
__record_result__('test1434', 'PASSING', result)

# Test 90
# --- translated method: test90 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderReader0 = strBuilder0.asReader()
string0 = "length must be valid"
result = oracle_deleteAll(strBuilder0, "length must be valid")
__record_result__('test90', 'PASSING', result)

# Test 10
# --- translated method: test10_dup1 ---
strBuilder0 = StrBuilder("oDXCOECz!&dv")
strBuilder1 = strBuilder0.append(False)
result = oracle_deleteAll(strBuilder0, "d/n&T;dlN~bM`S")
__record_result__('test10', 'PASSING', result)

# Test 6
# --- translated method: test6_dup2 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", CharSequence))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]")
strBuilder3 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
result = oracle_deleteAll(strBuilder1, "StrTokenizer[not tokenized yet]")
__record_result__('test6', 'PASSING', result)

# Test 4672
# --- translated method: test4672 ---
strBuilder0 = StrBuilder("(Fs")
strBuilder1 = StrBuilder()
strBuilder2 = strBuilder1.deleteAll("(Fs")
strBuilder3 = strBuilder2.deleteAll("(Fs")
strBuilder4 = StrBuilder()
strBuilder5 = StrBuilder()
strBuilder6 = StrBuilder("ol:Mhbz9")
result = oracle_deleteAll(strBuilder6, "ol:Mhbz9")
__record_result__('test4672', 'PASSING', result)
