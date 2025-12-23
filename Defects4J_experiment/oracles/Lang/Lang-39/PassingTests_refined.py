import os, glob, jpype, jpype.imports

# --------- JVM + CLASSPATH SETUP ----------
BUNDLE = r"Defects4J\Lang-39b-bundle"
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

from java.util import PriorityQueue
from java.util import SortedSet
from java.util import TreeSet
from java.util import HashSet
from java.util import LinkedHashSet
from java.io import StringWriter
from java.nio import CharBuffer
from java.util import ArrayDeque
from java.util import Iterator
from java.util import Locale
from java.util import Stack
from java.util import Vector
from org.apache.commons.lang3 import StringUtils
from java.util import ServiceLoader
from java.util import EnumSet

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
Iterator = JClass("java.util.Iterator")
LocaleCategory = Locale.Category
CharSequence = JClass("java.lang.CharSequence")
Iterable = JClass("java.lang.Iterable")
FilteringMode = Locale.FilteringMode

__record_result__('testunknown', 'PASSING', '__no_mut_call_found__')
# Test 1774
# --- translated method: test1774 ---
string0 = "java.vm.name"
string1 = StringUtils.replaceChars("u#/|77up", "file.separator", "BMd,[/X8J#")
int0 = (-1431)
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = "fR#Nx0f"
stringArray0[1] = "fR#Nx0f"
stringArray0[2] = "java.vm.name"
stringArray0[3] = "file.separator"
result = oracle_replaceEach(StringUtils, "fR#Nx0f", stringArray0, stringArray0)
__record_result__('test1774', 'PASSING', result)


# Test 252
# --- translated method: test252 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "|n@%JoS\"%TCji=/<M~%"
stringArray0[1] = "|n@%JoS\"%TCji=/<M~%"
stringArray0[2] = "|n@%JoS\"%TCji=/<M~%"
stringArray0[3] = "|n@%JoS\"%TCji=/<M~%"
stringArray0[4] = "|n@%JoS\"%TCji=/<M~%"
result = oracle_replaceEach(StringUtils, "|n@%JoS\"%TCji=/<M~%", stringArray0, stringArray0)
__record_result__('test252', 'PASSING', result)

# Test 59
# --- translated method: test59_dup1 ---
string0 = StringUtils.abbreviate(JObject(None, JClass("java.lang.String")), 32)
string2 = StringUtils.upperCase(JObject(None, JClass("java.lang.String")))
boolean0 = StringUtils.isWhitespace(JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = None
stringArray0[1] = None
stringArray0[2] = None
stringArray0[3] = ""
result = oracle_replaceEach(StringUtils, JObject(None, JClass("java.lang.String")), stringArray0, stringArray0)
__record_result__('test59', 'PASSING', result)

# Test 4191
# --- translated method: test4191 ---
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
string0 = StringUtils.defaultString(JObject(None, JClass("java.lang.String")), "x4")
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = "x4"
stringArray0[1] = "x4"
stringArray0[2] = "x4"
stringArray0[3] = "x4"
result = oracle_replaceEach(StringUtils, "x4", stringArray0, stringArray0)
__record_result__('test4191', 'PASSING', result)

# Test 525
# --- translated method: test525 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "TimeToLive of "
stringArray0[1] = "TimeToLive of "
stringArray0[2] = "TimeToLive of "
result = oracle_replaceEach(StringUtils, "org.", stringArray0, stringArray0)
__record_result__('test525', 'PASSING', result)

# Test 3696
# --- translated method: test3696 ---
stringArray0 = Locale.getISOLanguages()
result = oracle_replaceEach(StringUtils, "2icalmark", stringArray0, stringArray0)
__record_result__('test3696', 'PASSING', result)

# Test 3897
# --- translated method: test3897 ---
stringArray0 = Locale.getISOLanguages()
result = oracle_replaceEach(StringUtils, "2icalmark", stringArray0, stringArray0)
__record_result__('test3897', 'PASSING', result)

# Test 3118
# --- translated method: test3118 ---
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4")
result = oracle_replaceEach(StringUtils, "can't find a public method for 'java.lang.Object@6cd35390.uWYk8rbU4M:vB", stringArray0, stringArray0)
__record_result__('test3118', 'PASSING', result)

# Test 1621
# --- translated method: test1621 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
objectArray0 = JArray(JClass("java.lang.Object"))(6)
object0 = Object()
objectArray0[0] = object0
object1 = Object()
objectArray0[1] = object1
object2 = Object()
objectArray0[2] = object2
object3 = Object()
objectArray0[3] = object3
object4 = Object()
objectArray0[4] = object4
object5 = Object()
objectArray0[5] = object5
boolean0 = StringUtils.isNotEmpty("java.lang.Object@7577a15ajava.lang.Object@2c869484java.lang.Object@289a954bjava.lang.Object@430235bcjava.lang.Object@b3721f7java.lang.Object@138da6a1")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "java.lang.Object@7577a15ajava.lang.Object@2c869484java.lang.Object@289a954bjava.lang.Object@430235bcjava.lang.Object@b3721f7java.lang.Object@138da6a1"
stringArray0[1] = "java.lang.Object@7577a15ajava.lang.Object@2c869484java.lang.Object@289a954bjava.lang.Object@430235bcjava.lang.Object@b3721f7java.lang.Object@138da6a1"
stringArray0[2] = "java.lang.Object@7577a15ajava.lang.Object@2c869484java.lang.Object@289a954bjava.lang.Object@430235bcjava.lang.Object@b3721f7java.lang.Object@138da6a1"
stringArray0[3] = "java.lang.Object@7577a15ajava.lang.Object@2c869484java.lang.Object@289a954bjava.lang.Object@430235bcjava.lang.Object@b3721f7java.lang.Object@138da6a1"
stringArray0[4] = "java.lang.Object@7577a15ajava.lang.Object@2c869484java.lang.Object@289a954bjava.lang.Object@430235bcjava.lang.Object@b3721f7java.lang.Object@138da6a1"
stringArray0[5] = "java.lang.Object@7577a15ajava.lang.Object@2c869484java.lang.Object@289a954bjava.lang.Object@430235bcjava.lang.Object@b3721f7java.lang.Object@138da6a1"
result = oracle_replaceEach(StringUtils, "java.lang.Object@7577a15ajava.lang.Object@2c869484java.lang.Object@289a954bjava.lang.Object@430235bcjava.lang.Object@b3721f7java.lang.Object@138da6a1", stringArray0, stringArray0)
__record_result__('test1621', 'PASSING', result)

# Test 2350
# --- translated method: test2350 ---
string0 = StringUtils.removeEnd("+byM?=r%onDfU>w%>", "+byM?=r%onDfU>w%>")
stringArray0 = JArray(JClass("java.lang.String"))(0)
result = oracle_replaceEach(StringUtils, "+byM?=r%onDfU>w%>", stringArray0, stringArray0)
__record_result__('test2350', 'PASSING', result)

# Test 2188
# --- translated method: test2188 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
objectArray0 = JArray(JClass("java.lang.Object"))(6)
object0 = Object()
objectArray0[0] = object0
object1 = Object()
objectArray0[1] = object1
object2 = Object()
objectArray0[2] = object2
object3 = Object()
objectArray0[3] = object3
object4 = Object()
objectArray0[4] = object4
object5 = Object()
objectArray0[5] = object5
boolean0 = StringUtils.isNotEmpty("java.lang.Object@66a20d02java.lang.Object@4fd800eajava.lang.Object@4d9b6c7ejava.lang.Object@3b7893c3java.lang.Object@4d4453b3java.lang.Object@4294d5a1")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "java.lang.Object@66a20d02java.lang.Object@4fd800eajava.lang.Object@4d9b6c7ejava.lang.Object@3b7893c3java.lang.Object@4d4453b3java.lang.Object@4294d5a1"
stringArray0[1] = "java.lang.Object@66a20d02java.lang.Object@4fd800eajava.lang.Object@4d9b6c7ejava.lang.Object@3b7893c3java.lang.Object@4d4453b3java.lang.Object@4294d5a1"
stringArray0[2] = "java.lang.Object@66a20d02java.lang.Object@4fd800eajava.lang.Object@4d9b6c7ejava.lang.Object@3b7893c3java.lang.Object@4d4453b3java.lang.Object@4294d5a1"
stringArray0[3] = "java.lang.Object@66a20d02java.lang.Object@4fd800eajava.lang.Object@4d9b6c7ejava.lang.Object@3b7893c3java.lang.Object@4d4453b3java.lang.Object@4294d5a1"
stringArray0[4] = "java.lang.Object@66a20d02java.lang.Object@4fd800eajava.lang.Object@4d9b6c7ejava.lang.Object@3b7893c3java.lang.Object@4d4453b3java.lang.Object@4294d5a1"
stringArray0[5] = "java.lang.Object@66a20d02java.lang.Object@4fd800eajava.lang.Object@4d9b6c7ejava.lang.Object@3b7893c3java.lang.Object@4d4453b3java.lang.Object@4294d5a1"
result = oracle_replaceEach(StringUtils, "java.lang.Object@66a20d02java.lang.Object@4fd800eajava.lang.Object@4d9b6c7ejava.lang.Object@3b7893c3java.lang.Object@4d4453b3java.lang.Object@4294d5a1", stringArray0, stringArray0)
__record_result__('test2188', 'PASSING', result)

# Test 1019
# --- translated method: test1019 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
objectArray0 = JArray(JClass("java.lang.Object"))(6)
object0 = Object()
objectArray0[0] = object0
object1 = Object()
objectArray0[1] = object1
object2 = Object()
objectArray0[2] = object2
object3 = Object()
objectArray0[3] = object3
object4 = Object()
objectArray0[4] = object4
object5 = Object()
objectArray0[5] = object5
boolean0 = StringUtils.isNotEmpty("java.lang.Object@58ce5274java.lang.Object@74d659aajava.lang.Object@7e0b5286java.lang.Object@426c8effjava.lang.Object@689b2934java.lang.Object@2e462684")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "java.lang.Object@58ce5274java.lang.Object@74d659aajava.lang.Object@7e0b5286java.lang.Object@426c8effjava.lang.Object@689b2934java.lang.Object@2e462684"
stringArray0[1] = "java.lang.Object@58ce5274java.lang.Object@74d659aajava.lang.Object@7e0b5286java.lang.Object@426c8effjava.lang.Object@689b2934java.lang.Object@2e462684"
stringArray0[2] = "java.lang.Object@58ce5274java.lang.Object@74d659aajava.lang.Object@7e0b5286java.lang.Object@426c8effjava.lang.Object@689b2934java.lang.Object@2e462684"
stringArray0[3] = "java.lang.Object@58ce5274java.lang.Object@74d659aajava.lang.Object@7e0b5286java.lang.Object@426c8effjava.lang.Object@689b2934java.lang.Object@2e462684"
stringArray0[4] = "java.lang.Object@58ce5274java.lang.Object@74d659aajava.lang.Object@7e0b5286java.lang.Object@426c8effjava.lang.Object@689b2934java.lang.Object@2e462684"
stringArray0[5] = "java.lang.Object@58ce5274java.lang.Object@74d659aajava.lang.Object@7e0b5286java.lang.Object@426c8effjava.lang.Object@689b2934java.lang.Object@2e462684"
result = oracle_replaceEach(StringUtils, "java.lang.Object@58ce5274java.lang.Object@74d659aajava.lang.Object@7e0b5286java.lang.Object@426c8effjava.lang.Object@689b2934java.lang.Object@2e462684", stringArray0, stringArray0)
__record_result__('test1019', 'PASSING', result)

# Test 93
# --- translated method: test93 ---
string0 = StringUtils.removeEnd("+byM?=r%onDfU>w%>", "+byM?=r%onDfU>w%>")
char0 = '_'
stringArray0 = JArray(JClass("java.lang.String"))(0)
result = oracle_replaceEach(StringUtils, "+byM?=r%onDfU>w%>", stringArray0, stringArray0)
__record_result__('test93', 'PASSING', result)

# Test 2111
# --- translated method: test2111 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(0)
result = oracle_replaceEach(StringUtils, "lzMFnC?P", stringArray0, stringArray0)
__record_result__('test2111', 'PASSING', result)

# Test 61
# --- translated method: test61 ---
string0 = StringUtils.uncapitalize("")
stringArray0 = JArray(JClass("java.lang.String"))(0)
result = oracle_replaceEach(StringUtils, "", stringArray0, stringArray0)
__record_result__('test61', 'PASSING', result)

# Test 41
# --- translated method: test41 ---
string0 = "V"
int0 = StringUtils.lastIndexOf("V", 'n', (-3973))
string1 = StringUtils.overlay("08BXs", "08BXs", (-1), (-990))
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "08BXs08BXs"
stringArray0[1] = "A}{#IyTx0B"
stringArray0[2] = "V"
result = oracle_replaceEach(StringUtils, "08BXs", stringArray0, stringArray0)
__record_result__('test41', 'PASSING', result)

# Test 7537
# --- translated method: test7537 ---
string0 = StringUtils.mid("Ai(oM&<da", 76, 76)
stack0 = Stack()
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = ""
stringArray0[1] = ""
stringArray0[2] = "Ai(oM&<da"
string1 = "orfu03vrf"
stringArray0[3] = "orfu03vrf"
stringArray0[4] = "Ai(oM&<da"
int0 = StringUtils.indexOfAny("Ai(oM&<da", stringArray0)
result = oracle_replaceEach(StringUtils, "orfu03vrf", stringArray0, stringArray0)
__record_result__('test7537', 'PASSING', result)

# Test 780
# --- translated method: test780 ---
string0 = StringUtils.mid("Ai(oM&<da", 76, 0)
stack0 = Stack()
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = ""
stringArray0[1] = "ybe.cq.o"
stringArray0[2] = "Ai(oM&<da"
stringArray0[3] = "orfu03vrf"
stringArray0[4] = "Ai(oM&<da"
int0 = StringUtils.indexOfAny("Ai(oM&<da", stringArray0)
result = oracle_replaceEach(StringUtils, "orfu03vrf", stringArray0, stringArray0)
__record_result__('test780', 'PASSING', result)

# Test 3016
# --- translated method: test3016 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
locale_Category0 = Locale.Category.FORMAT
enumSet0 = EnumSet.of(locale_Category0)
result = oracle_replaceEach(StringUtils, ".'Vhy@U", stringArray0, stringArray0)
__record_result__('test3016', 'PASSING', result)

# Test 1159
# --- translated method: test1159 ---
string0 = StringUtils.substring("?hE5rAXR*.EWLl@", 3, (-389))
int0 = StringUtils.ordinalIndexOf("?hE5rAXR*.EWLl@", "\"NR RaGy", 0)
boolean0 = StringUtils.isAlphaSpace("xP3Zg`kKG0")
string1 = StringUtils.center("xP3Zg`kKG0", 3)
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "\"NR RaGy"
stringArray0[1] = "?hE5rAXR*.EWLl@"
stringArray0[2] = "xP3Zg`kKG0"
stringArray0[3] = ""
stringArray0[4] = "xP3Zg`kKG0"
stringArray0[5] = "\"NR RaGy"
result = oracle_replaceEach(StringUtils, "xP3Zg`kKG0", stringArray0, stringArray0)
__record_result__('test1159', 'PASSING', result)

# Test 21
# --- translated method: test21_dup1 ---
string0 = StringUtils.stripStart("", "")
string1 = StringUtils.swapCase("")
boolean0 = StringUtils.isNumeric("")
stringArray0 = JArray(JClass("java.lang.String"))(0)
result = oracle_replaceEach(StringUtils, "", stringArray0, stringArray0)
__record_result__('test21', 'PASSING', result)

# Test 590
# --- translated method: test590 ---
int0 = StringUtils.indexOfDifference("", "")
int1 = StringUtils.indexOfAnyBut("", "&*r1VX[RJZGa")
boolean0 = StringUtils.equals("", "O6")
string0 = None
boolean1 = StringUtils.isAllUpperCase(JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = None
stringArray0[1] = ""
stringArray0[2] = ""
stringArray0[3] = None
stringArray0[4] = ""
result = oracle_replaceEach(StringUtils, JObject(None, JClass("java.lang.String")), stringArray0, stringArray0)
__record_result__('test590', 'PASSING', result)

# Test 4636
# --- translated method: test4636 ---
int0 = StringUtils.indexOfAnyBut("file.separator", "Tg; B")
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = "/{}"
stringArray0[1] = "Tg; B"
stringArray0[2] = "Tg; B"
stringArray0[3] = ":ivg. "
result = oracle_replaceEach(StringUtils, "/{}", stringArray0, stringArray0)
__record_result__('test4636', 'PASSING', result)

# Test 3433
# --- translated method: test3433 ---
string0 = ""
stringArray0 = JArray(JClass("java.lang.String"))(2)
stringArray0[0] = "org.apache.commons.lang3.StringUtils"
stringArray0[1] = ""
string1 = StringUtils.replaceEachRepeatedly("", stringArray0, stringArray0)
result = oracle_replaceEach(StringUtils, "9cLQ*", stringArray0, stringArray0)
__record_result__('test3433', 'PASSING', result)

# Test 1073
# --- translated method: test1073 ---
string0 = StringUtils.overlay(JObject(None, JClass("java.lang.String")), ";H", 0, 0)
stringArray0 = JArray(JClass("java.lang.String"))(0)
stringArray1 = StringUtils.stripAll(stringArray0, JObject(None, JClass("java.lang.String")))
string1 = StringUtils.mid(":G^z", 13, 0)
boolean0 = StringUtils.isWhitespace(":G^z")
string2 = StringUtils.replace("6.0", "", ":G^z", 0)
string4 = " vs "
stringArray2 = StringUtils.splitPreserveAllTokens("=rXy", " vs ", 0)
locale0 = Locale("]", ")?Q3be", "HS")
string6 = StringUtils.replaceEachRepeatedly("|/x]WrC<:Ltl?LG", stringArray1, stringArray0)
result = oracle_replaceEach(StringUtils, "|/x]WrC<:Ltl?LG", stringArray2, stringArray0)
__record_result__('test1073', 'PASSING', result)


# Test 3148
# --- translated method: test3148 ---
#string1 = StringUtils.leftPad("", 1738, "y(\"P")
string1 = StringUtils.replaceOnce("y(\"P", "y(\"P", "y(\"P")
string2 = StringUtils.strip(string0, "")
string3 = StringUtils.strip("[Defects4J_BugReport_Violation]", "y(\"P")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "y(\"P"
stringArray0[1] = "[Defects4J_BugReport_Violation]"
stringArray0[2] = string0
result = oracle_replaceEach(StringUtils, "[Defects4J_BugReport_Violation]", stringArray0, stringArray0)
__record_result__('test3148', 'PASSING', result)

# Test 3744
# --- translated method: test3744 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[2] = "htByR6j}vt"
boolean0 = StringUtils.isWhitespace("htByR6j}vt")
stringArray1 = StringUtils.splitPreserveAllTokens("htByR6j}vt", "ClassNotFoundException occurred during 1.6 backcompat code")
result = oracle_replaceEach(StringUtils, "", stringArray0, stringArray1)
__record_result__('test3744', 'PASSING', result)

# Test 3148
# --- translated method: test3148 ---
string1 = StringUtils.replaceOnce("y(\"P", "y(\"P", "y(\"P")
string2 = StringUtils.strip(string0, "")
string3 = StringUtils.strip("[Defects4J_BugReport_Violation]", "y(\"P")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "y(\"P"
stringArray0[1] = "[Defects4J_BugReport_Violation]"
stringArray0[2] = string0
result = oracle_replaceEach(StringUtils, "[Defects4J_BugReport_Violation]", stringArray0, stringArray0)
__record_result__('test3148', 'PASSING', result)

# Test 3744
# --- translated method: test3744 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[2] = "htByR6j}vt"
boolean0 = StringUtils.isWhitespace("htByR6j}vt")
stringArray1 = StringUtils.splitPreserveAllTokens("htByR6j}vt", "ClassNotFoundException occurred during 1.6 backcompat code")
result = oracle_replaceEach(StringUtils, "", stringArray0, stringArray1)
__record_result__('test3744', 'PASSING', result)

# Test 3148
# --- translated method: test3148 ---
string1 = StringUtils.replaceOnce("y(\"P", "y(\"P", "y(\"P")
string2 = StringUtils.strip(string0, "")
string3 = StringUtils.strip("[Defects4J_BugReport_Violation]", "y(\"P")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "y(\"P"
stringArray0[1] = "[Defects4J_BugReport_Violation]"
stringArray0[2] = string0
result = oracle_replaceEach(StringUtils, "[Defects4J_BugReport_Violation]", stringArray0, stringArray0)
__record_result__('test3148', 'PASSING', result)

# Test 3517
# --- translated method: test3517 ---
stringArray0 = StringUtils.splitPreserveAllTokens("<M9N[")
boolean0 = StringUtils.endsWithIgnoreCase("pbn5", "\"Cre")
stringArray1 = StringUtils.split("", "", 7)
string0 = StringUtils.defaultString("<M9N[", "\"Cre")
string1 = StringUtils.repeat("", "\"Cre", 0)
string2 = StringUtils.removeStart("", "<M9N[")
string3 = StringUtils.replaceEachRepeatedly("LINUX", stringArray0, stringArray0)
string5 = StringUtils.repeat("", 8192)
string6 = StringUtils.strip("o/Res")
string7 = StringUtils.substring("5m;dV_~C~qX;", 486, 10)
string8 = StringUtils.remove("", "")
string9 = StringUtils.defaultIfEmpty("", "c(/Rh9dZM\"")
boolean1 = StringUtils.contains("", "X:UB$RC")
boolean2 = StringUtils.isWhitespace("<M9N[")
stringArray2 = StringUtils.splitPreserveAllTokens("LINUX", "")
result = oracle_replaceEach(StringUtils, "LINUX", stringArray0, stringArray1)
__record_result__('test3517', 'PASSING', result)

# Test 2590
# --- translated method: test2590 ---
string0 = StringUtils.left("/JQkzqI@dS-5Qj$#,9[", (-247))
boolean0 = StringUtils.startsWith("/JQkzqI@dS-5Qj$#,9[", "k")
string1 = "IllegalAccessException occurred during 1.6 backcompat code"
string2 = StringUtils.removeEndIgnoreCase("/JQkzqI@dS-5Qj$#,9[", "IllegalAccessException occurred during 1.6 backcompat code")
boolean1 = StringUtils.isNotBlank("IllegalAccessException occurred during 1.6 backcompat code")
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray0[0] = "k"
result = oracle_replaceEach(StringUtils, "ClassNotFoundException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test2590', 'PASSING', result)

# Test 2614
# --- translated method: test2614 ---
string0 = StringUtils.remove("java.text.Normalizer", 'w')
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "@+nNx_e5"
stringArray0[1] = "@+nNx_e5"
stringArray0[2] = "java.text.Normalizer"
stringArray0[3] = "java.text.Normalizer"
stringArray0[4] = "@+nNx_e5"
stringArray0[5] = "@+nNx_e5"
result = oracle_replaceEach(StringUtils, "@+nNx_e5", stringArray0, stringArray0)
__record_result__('test2614', 'PASSING', result)

# Test 1942
# --- translated method: test1942 ---
string0 = StringUtils.swapCase("/JQkzqI@dS-5Qj$#,9[")
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "/JQkzqI@dS-5Qj$#,9["
stringArray0[1] = "/jqKZQi@Ds-5qJ$#,9["
stringArray0[2] = "/JQkzqI@dS-5Qj$#,9["
stringArray0[3] = ""
stringArray0[4] = "k"
result = oracle_replaceEach(StringUtils, "/JQkzqI@dS-5Qj$#,9[", stringArray0, stringArray0)
__record_result__('test1942', 'PASSING', result)

# Test 2962
# --- translated method: test2962 ---
string0 = "', is neither of type Map.Entry nor n Array"
int0 = StringUtils.indexOfAnyBut("', is neither of type Map.Entry nor n Array", "', is neither of type Map.Entry nor n Array")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "', is neither of type Map.Entry nor n Array"
stringArray0[1] = "', is neither of type Map.Entry nor n Array"
stringArray0[2] = "1.5"
int1 = StringUtils.lastIndexOfAny("1.5", stringArray0)
result = oracle_replaceEach(StringUtils, "L*N", stringArray0, stringArray0)
__record_result__('test2962', 'PASSING', result)

# Test 3273
# --- translated method: test3273 ---
string1 = StringUtils.mid("o[A>#]SzD`r1BT", 7, 16)
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "H`@F$"
stringArray0[1] = "H`@F$"
stringArray0[2] = "o[A>#]SzD`r1BT"
stringArray0[3] = "Cs]O^:"
stringArray0[4] = " vs "
result = oracle_replaceEach(StringUtils, JObject(None, JClass("java.lang.String")), stringArray0, stringArray0)
__record_result__('test3273', 'PASSING', result)

# Test 3893
# --- translated method: test3893 ---
string0 = StringUtils.center("HL,", 237)
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "HL,"
stringArray0[1] = "HL,"
stringArray0[2] = "]?`L|[X)"
stringArray0[3] = "HL,"
stringArray0[4] = "4>|)I12k8hx(O+:b"
stringArray0[5] = "RBw'`Ep"
result = oracle_replaceEach(StringUtils, "4>|)I12k8hx(O+:b", stringArray0, stringArray0)
__record_result__('test3893', 'PASSING', result)

# Test 1158
# --- translated method: test1158 ---
int0 = StringUtils.indexOfAnyBut("?Z8X9aVf2/3nY", "?Z8X9aVf2/3nY")
boolean0 = StringUtils.isBlank("', is neither of type Map.Entry nor n Array")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "', is neither of type Map.Entry nor n Array"
stringArray0[1] = "?Z8X9aVf2/3nY"
stringArray0[2] = "1.5"
int1 = StringUtils.lastIndexOfAny("1.5", stringArray0)
result = oracle_replaceEach(StringUtils, "1.5", stringArray0, stringArray0)
__record_result__('test1158', 'PASSING', result)

# Test 864
# --- translated method: test864 ---
string0 = "yZB$Nsld[:Dj1:t<"
int0 = StringUtils.indexOfAnyBut("yZB$Nsld[:Dj1:t<", "?Z8X9aVf2/3nY")
boolean0 = StringUtils.isBlank("?Z8X9aVf2/3nY")
stringArray0 = JArray(JClass("java.lang.String"))(2)
stringArray0[0] = "?Z8X9aVf2/3nY"
stringArray0[1] = "?Z8X9aVf2/3nY"
int1 = StringUtils.lastIndexOfAny("java.vm.version", stringArray0)
result = oracle_replaceEach(StringUtils, "L*N", stringArray0, stringArray0)
__record_result__('test864', 'PASSING', result)

# Test 2593
# --- translated method: test2593 ---
int0 = StringUtils.countMatches("Solaris", "3cueC0dhpTla")
boolean0 = StringUtils.contains("Solaris", "Mpy;>%W:A,Ra&'c")
string0 = StringUtils.swapCase("S")
stringArray0 = StringUtils.splitByCharacterTypeCamelCase(">Z~s/W")
result = oracle_replaceEach(StringUtils, ">Z~s/W", stringArray0, stringArray0)
__record_result__('test2593', 'PASSING', result)

# Test 3244
# --- translated method: test3244 ---
stringArray0 = StringUtils.splitByCharacterTypeCamelCase(JObject("The stripAccentsJObject(method is not supported until Java 1.6", JClass("java.lang.String")))
char0 = 'p'
result = oracle_replaceEach(StringUtils, "Minimum abbreviation width with offset is 7", stringArray0, stringArray0)
__record_result__('test3244', 'PASSING', result)

# Test 2831
# --- translated method: test2831 ---
int0 = StringUtils.countMatches("Solaris", "3cueC0dhpTla")
boolean0 = StringUtils.contains("Solaris", "Mpy;>%W:A,Ra&'c")
string0 = "S"
string1 = StringUtils.swapCase("S")
stringArray0 = StringUtils.splitByCharacterTypeCamelCase(">Z~s/W")
result = oracle_replaceEach(StringUtils, ">Z~s/W", stringArray0, stringArray0)
__record_result__('test2831', 'PASSING', result)

# Test 2257
# --- translated method: test2257 ---
stringArray0 = JArray(JClass("java.lang.String"))(6)
string0 = StringUtils.swapCase("g$wth")
stringArray1 = StringUtils.splitByCharacterTypeCamelCase(">Z~s/W")
result = oracle_replaceEach(StringUtils, "G$WTH", stringArray0, stringArray1)
__record_result__('test2257', 'PASSING', result)

# Test 1895
# --- translated method: test1895 ---
int0 = StringUtils.countMatches("Solaris", "3cueC0dhpTla")
boolean0 = StringUtils.contains("Solaris", "Mpy;>%W:A,Ra&'c")
string0 = StringUtils.swapCase("S")
stringArray0 = StringUtils.splitByCharacterTypeCamelCase(">Z~s/W")
result = oracle_replaceEach(StringUtils, ">Z~s/W", stringArray0, stringArray0)
__record_result__('test1895', 'PASSING', result)

# Test 1245
# --- translated method: test1245 ---
int0 = StringUtils.countMatches("Solaris", "3cueC0dhpTla")
boolean0 = StringUtils.contains("Solaris", "Mpy;>%W:A,Ra&'c")
string0 = StringUtils.swapCase("S")
stringArray0 = StringUtils.splitByCharacterTypeCamelCase(">Z~s/W")
result = oracle_replaceEach(StringUtils, ">Z~s/W", stringArray0, stringArray0)
__record_result__('test1245', 'PASSING', result)

# Test 2334
# --- translated method: test2334 ---
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray0[0] = "3G?X5!"
result = oracle_replaceEach(StringUtils, "3G?X5!", stringArray0, stringArray0)
__record_result__('test2334', 'PASSING', result)

# Test 2243
# --- translated method: test2243 ---
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray0[0] = "V`<o+D#GV$"
stringArray1 = StringUtils.stripAll(stringArray0, "V`<o+D#GV$")
boolean0 = StringUtils.isAlpha("V`<o+D#GV$")
string0 = StringUtils.substringBeforeLast("V`<o+D#GV$", "V`<o+D#GV$")
linkedHashSet0 = LinkedHashSet()
linkedHashSet0.clear()
string1 = "Gd$)kq[,6\\b"
boolean1 = StringUtils.isAlphaSpace("V`<o+D#GV$")
string2 = StringUtils.chomp("V`<o+D#GV$", "")
result = oracle_replaceEach(StringUtils, "=", stringArray1, stringArray0)
__record_result__('test2243', 'PASSING', result)

# Test 2042
# --- translated method: test2042 ---
linkedHashSet0 = LinkedHashSet()
boolean0 = linkedHashSet0.add("")
class0 = JClass("java.lang.Object")
serviceLoader0 = ServiceLoader.load(class0)
char0 = '\"'
string1 = StringUtils.chomp("5q!", "")
string2 = "="
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray0[0] = "="
result = oracle_replaceEach(StringUtils, "5._(=6`2U", stringArray0, stringArray0)
__record_result__('test2042', 'PASSING', result)

# Test 2042
# --- translated method: test2042 ---
linkedHashSet0 = LinkedHashSet()
boolean0 = linkedHashSet0.add("")
class0 = JClass("java.lang.Object")
serviceLoader0 = ServiceLoader.load(class0)
char0 = '\"'
string1 = StringUtils.chomp("5q!", "")
string2 = "="
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray0[0] = "="
result = oracle_replaceEach(StringUtils, "5._(=6`2U", stringArray0, stringArray0)
__record_result__('test2042', 'PASSING', result)

# Test 800
# --- translated method: test800 ---
locale0 = Locale.forLanguageTag("")
class0 = JClass("java.lang.Object")
serviceLoader0 = ServiceLoader.load(class0)
string1 = StringUtils.chomp("LfjsaEJ+D", "5q!")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "5q!"
stringArray0[1] = "5.1"
stringArray0[2] = ""
stringArray0[3] = "="
stringArray0[4] = "LfjsaEJ+D"
stringArray0[5] = "5._(=6`2U"
stringArray0[6] = "LfjsaEJ+D"
stringArray0[7] = "="
stringArray0[8] = "LfjsaEJ+D"
result = oracle_replaceEach(StringUtils, "=", stringArray0, stringArray0)
__record_result__('test800', 'PASSING', result)

# Test 921
# --- translated method: test921 ---
stringUtils0 = StringUtils()
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = ""
stringArray0[1] = "R$3`"
stringArray0[2] = "NFD"
stringArray0[3] = "org.apache.commons.lang3.ArrayUtils"
stringArray0[4] = "org.apache.commons.lang3.ArrayUtils"
stringArray0[5] = ")4Ob%Tyn/hR&0%@!|]r"
stringArray0[6] = "org.apache.commons.lang3.ArrayUtils"
stringArray0[7] = "org.apache.commons.lang3.ArrayUtils"
result = oracle_replaceEach(StringUtils, JObject(None, JClass("java.lang.String")), stringArray0, stringArray0)
__record_result__('test921', 'PASSING', result)

# Test 2143
# --- translated method: test2143 ---
stringUtils0 = StringUtils()
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = ""
stringArray0[1] = "R$3`"
stringArray0[2] = "NFD"
stringArray0[3] = "org.apache.commons.lang3.ArrayUtils"
stringArray0[4] = "org.apache.commons.lang3.ArrayUtils"
stringArray0[5] = ")4Ob%Tyn/hR&0%@!|]r"
stringArray0[6] = "R$3`"
stringArray0[7] = "org.apache.commons.lang3.ArrayUtils"
result = oracle_replaceEach(StringUtils, JObject(None, JClass("java.lang.String")), stringArray0, stringArray0)
__record_result__('test2143', 'PASSING', result)

# Test 1971
# --- translated method: test1971 ---
stringArray0 = StringUtils.splitByWholeSeparator("FMEloi#+", "FMEloi#+")
string1 = StringUtils.chop("java.vendor")
result = oracle_replaceEach(StringUtils, "", stringArray0, stringArray0)
__record_result__('test1971', 'PASSING', result)

# Test 602
# --- translated method: test602 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
result = oracle_replaceEach(StringUtils, JObject(None, JClass("java.lang.String")), stringArray0, stringArray0)
__record_result__('test602', 'PASSING', result)

# Test 1599
# --- translated method: test1599 ---
stringArray0 = StringUtils.split("*Me0Yz/E", '/')
boolean0 = StringUtils.isAlphanumeric("*Me0Yz/E")
string1 = StringUtils.abbreviate("~>y#Rp[g", 1187)
string2 = StringUtils.getCommonPrefix(stringArray0)
string3 = "-U?rAJ?SAHnG*: $"
int0 = StringUtils.countMatches("Myv", "*Me0Yz/E")
string4 = StringUtils.stripEnd("OU%r8CT_", "OU%r8CT_")
string5 = StringUtils.lowerCase("-U?rAJ?SAHnG*: $")
string7 = "k&FNF%-/3@$~$"
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test1599', 'PASSING', result)

# Test 1183
# --- translated method: test1183 ---
stringArray0 = StringUtils.split("*Me0Yz/E", '/')
boolean0 = StringUtils.isAlphanumeric("*Me0Yz/E")
string1 = StringUtils.abbreviate("~>y#Rp[g", 1187)
string2 = StringUtils.getCommonPrefix(stringArray0)
string3 = "-U?rAJ?SAHnG*: $"
int0 = StringUtils.countMatches("Myv", "*Me0Yz/E")
string4 = StringUtils.stripEnd("OU%r8CT_", "OU%r8CT_")
string5 = StringUtils.lowerCase("-U?rAJ?SAHnG*: $")
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test1183', 'PASSING', result)

# Test 3445
# --- translated method: test3445 ---
objectArray0 = JArray(JClass("java.lang.Object"))(0)
string1 = "\\u"
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = ""
stringArray0[1] = "AIX"
stringArray0[2] = ""
stringArray0[3] = string1
stringArray0[4] = ""
stringArray0[5] = ""
result = oracle_replaceEach(StringUtils, string1, stringArray0, stringArray0)
__record_result__('test3445', 'PASSING', result)

# Test 2936
# --- translated method: test2936 ---
string0 = StringUtils.left("fileB.separatoH", 128)
string1 = "Index: "
char0 = '`'
boolean0 = StringUtils.contains("Index: ", '`')
string2 = StringUtils.right("NFD", 391)
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "NFD"
stringArray0[1] = "Index: "
string3 = "..."
stringArray0[2] = "..."
stringArray0[3] = "NFD"
stringArray0[4] = "fileB.separatoH"
stringArray0[5] = "NFD"
result = oracle_replaceEach(StringUtils, "NFD", stringArray0, stringArray0)
__record_result__('test2936', 'PASSING', result)

# Test 3139
# --- translated method: test3139 ---
string0 = StringUtils.left("fileB.separatoH", 128)
char0 = '`'
boolean0 = StringUtils.contains("Index: ", '`')
string1 = StringUtils.right("NFD", 391)
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "NFD"
stringArray0[1] = "Index: "
stringArray0[2] = "..."
stringArray0[3] = "NFD"
stringArray0[4] = "fileB.separatoH"
stringArray0[5] = "NFD"
result = oracle_replaceEach(StringUtils, "NFD", stringArray0, stringArray0)
__record_result__('test3139', 'PASSING', result)

# Test 2739
# --- translated method: test2739 ---
string0 = StringUtils.left("fileB.separatoH", 128)
char0 = '`'
boolean0 = StringUtils.contains("fileB.separatoH", '`')
string1 = StringUtils.right("NFD", 391)
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "NFD"
stringArray0[1] = "fileB.separatoH"
stringArray0[2] = "fileB.separatoH"
stringArray0[3] = "NFD"
stringArray0[4] = "fileB.separatoH"
stringArray0[5] = "NFD"
result = oracle_replaceEach(StringUtils, "NFD", stringArray0, stringArray0)
__record_result__('test2739', 'PASSING', result)

# Test 3404
# --- translated method: test3404 ---
string0 = StringUtils.left("fileB.separatoH", 128)
char0 = '`'
boolean0 = StringUtils.contains("Index: ", '`')
string1 = StringUtils.right("NFD", 128)
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "NFD"
stringArray0[1] = "Index: "
stringArray0[2] = "..."
stringArray0[3] = "NFD"
stringArray0[4] = "fileB.separatoH"
stringArray0[5] = "NFD"
result = oracle_replaceEach(StringUtils, "NFD", stringArray0, stringArray0)
__record_result__('test3404', 'PASSING', result)

# Test 3574
# --- translated method: test3574 ---
string0 = StringUtils.left("fileB.separatoH", 128)
char0 = '`'
boolean0 = StringUtils.contains("fileB.separatoH", '`')
string1 = StringUtils.right("NFD", 391)
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "NFD"
stringArray0[1] = "fileB.separatoH"
stringArray0[2] = "fileB.separatoH"
stringArray0[3] = "NFD"
stringArray0[4] = "fileB.separatoH"
stringArray0[5] = "NFD"
result = oracle_replaceEach(StringUtils, "NFD", stringArray0, stringArray0)
__record_result__('test3574', 'PASSING', result)

# Test 2931
# --- translated method: test2931 ---
char0 = '`'
boolean0 = StringUtils.contains("Index: ", '`')
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "NFD"
stringArray0[1] = "e#yt;d4x+_m F-@?.g(M1#5Dz_rs1\"zO"
stringArray0[2] = "Index: "
result = oracle_replaceEach(StringUtils, "e#yt;d4x+_m F-@?.g(M1#5Dz_rs1\"zO", stringArray0, stringArray0)
__record_result__('test2931', 'PASSING', result)

# Test 2291
# --- translated method: test2291 ---
string0 = StringUtils.left("fileB.separatoH", 128)
boolean0 = StringUtils.contains("sjV~Cf", '`')
int0 = 391
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "NKD"
stringArray0[1] = "sjV~Cf"
stringArray0[2] = "..."
stringArray0[3] = "NKD"
stringArray0[4] = "fileB.separatoH"
stringArray0[5] = "NKD````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````"
result = oracle_replaceEach(StringUtils, "NKD````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````", stringArray0, stringArray0)
__record_result__('test2291', 'PASSING', result)

# Test 3783
# --- translated method: test3783 ---
string0 = StringUtils.left("fileB.separatoH", 128)
int0 = 391
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "NKD"
stringArray0[1] = "sjV~Cf"
stringArray0[2] = "..."
stringArray0[3] = "NKD"
stringArray0[4] = "fileB.separatoH"
stringArray0[5] = "NKD````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````"
result = oracle_replaceEach(StringUtils, "NKD````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````", stringArray0, stringArray0)
__record_result__('test3783', 'PASSING', result)

# Test 2330
# --- translated method: test2330_dup1 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[2] = "htByR6j}vt"
result = oracle_replaceEach(StringUtils, "java.awt.fonts", stringArray0, stringArray0)
__record_result__('test2330', 'PASSING', result)

# Test 3037
# --- translated method: test3037 ---
stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("ClassNotFoundException occurred during 1.6 backcompat code", "ClassNotFoundException occurred during 1.6 backcompat code", 2851)
result = oracle_replaceEach(StringUtils, "ClassNotFoundException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test3037', 'PASSING', result)

# Test 3558
# --- translated method: test3558 ---
stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("ClassNotFoundException occurred during 1.6 backcompat code", "ClassNotFoundException occurred during 1.6 backcompat code", 2851)
result = oracle_replaceEach(StringUtils, "ClassNotFoundException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test3558', 'PASSING', result)

# Test 2273
# --- translated method: test2273 ---
string0 = "ClassNotFoundException occurred during 1.6 backcompat code"
stringArray0 = StringUtils.splitPreserveAllTokens("ClassNotFoundException occurred during 1.6 backcompat code")
result = oracle_replaceEach(StringUtils, "ClassNotFoundException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test2273', 'PASSING', result)

# Test 1506
# --- translated method: test1506 ---
int0 = 2851
stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("ClassNotFoundException occurred during 1.6 backcompat code", "ClassNotFoundException occurred during 1.6 backcompat code", 2851)
result = oracle_replaceEach(StringUtils, "ClassNotFoundException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test1506', 'PASSING', result)

# Test 23
# --- translated method: test23 ---
string0 = StringUtils.replaceChars("", '#', 'I')
string1 = StringUtils.substringBetween("", "defects4j.instrumentation.enabled")
string2 = StringUtils.removeEnd("", "|nw@iP)Nwb5^@FAkr$")
stringArray0 = StringUtils.splitPreserveAllTokens("Index: ")
stringArray1 = StringUtils.splitByWholeSeparator("", JObject(None, JClass("java.lang.String")), (-1))
stringUtils0 = StringUtils()
int1 = (-3493)
string3 = StringUtils.center("", (-3493), "1Si/Y")
string5 = StringUtils.repeat("", (-1))
stringArray2 = StringUtils.splitByWholeSeparatorPreserveAllTokens("AUX", "")
result = oracle_replaceEach(StringUtils, "", stringArray1, stringArray1)
__record_result__('test23', 'PASSING', result)

# Test 2974
# --- translated method: test2974 ---
string0 = "(V`~iBV060-GQ"
string1 = "r`la.awt.fonts"
string2 = ""
string3 = StringUtils.substringAfter("(V`~iBV060-GQ", "`I=3%znm9pd")
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = "`I=3%znm9pd"
stringArray0[1] = "`I=3%znm9pd"
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray0[5] = "r`la.awt.fonts"
stringArray0[6] = "(V`~iBV060-GQ"
result = oracle_replaceEach(StringUtils, "", stringArray0, stringArray0)
__record_result__('test2974', 'PASSING', result)

# Test 2248
# --- translated method: test2248 ---
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray0[0] = "(V`iB060-G"
result = oracle_replaceEach(StringUtils, "(V`iB060-G", stringArray0, stringArray0)
__record_result__('test2248', 'PASSING', result)

# Test 2630
# --- translated method: test2630 ---
string0 = StringUtils.substringAfter("(V`~iBV060-GQ", "`I=3%znm9pd")
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[1] = "`I=3%znm9pd"
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray0[5] = "r`la.awt.fonts"
stringArray0[6] = "(V`~iBV060-GQ"
result = oracle_replaceEach(StringUtils, "", stringArray0, stringArray0)
__record_result__('test2630', 'PASSING', result)

# Test 1350
# --- translated method: test1350 ---
stringArray0 = JArray(JClass("java.lang.String"))(1)
stringArray0[0] = "(V`~iBV060-GQ"
result = oracle_replaceEach(StringUtils, "(V`~iBV060-GQ", stringArray0, stringArray0)
__record_result__('test1350', 'PASSING', result)

# Test 2952
# --- translated method: test2952 ---
stringArray0 = StringUtils.split("8")
string0 = StringUtils.lowerCase("J")
stringArray1 = StringUtils.splitByWholeSeparator("J", "8")
string1 = "g|[0T\""
result = oracle_replaceEach(StringUtils, "g|[0T\"", stringArray0, stringArray1)
__record_result__('test2952', 'PASSING', result)

# Test 2136
# --- translated method: test2136 ---
string0 = "\\u000"
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = string0
stringArray0[1] = string0
result = oracle_replaceEach(StringUtils, "4An;(,o-W`", stringArray0, stringArray0)
__record_result__('test2136', 'PASSING', result)


# Test 3767
# --- translated method: test3767 ---
boolean0 = StringUtils.equals("#x", "#x")
string0 = "Ww00b)Fi4q4i!Pk.>dE"
int0 = StringUtils.countMatches("Ww00b)Fi4q4i!Pk.>dE", "#x")
stringArray0 = StringUtils.splitByCharacterType("#x")
boolean1 = StringUtils.isAlpha("#x")
stringArray1 = StringUtils.stripAll(stringArray0)
string1 = StringUtils.right("boolean", 0)
result = oracle_replaceEach(StringUtils, "#x", stringArray1, stringArray0)
__record_result__('test3767', 'PASSING', result)

# Test 3767
# --- translated method: test3767 ---
boolean0 = StringUtils.equals("#x", "#x")
string0 = "Ww00b)Fi4q4i!Pk.>dE"
int0 = StringUtils.countMatches("Ww00b)Fi4q4i!Pk.>dE", "#x")
stringArray0 = StringUtils.splitByCharacterType("#x")
boolean1 = StringUtils.isAlpha("#x")
stringArray1 = StringUtils.stripAll(stringArray0)
string1 = StringUtils.right("boolean", 0)
result = oracle_replaceEach(StringUtils, "#x", stringArray1, stringArray0)
__record_result__('test3767', 'PASSING', result)

# Test 3281
# --- translated method: test3281 ---
boolean0 = StringUtils.equals("#f*x", "#f*x")
int0 = StringUtils.countMatches("Ww00b)Fi4q4i!Pk.>dE", "#f*x")
stringArray0 = StringUtils.splitByCharacterType("#f*x")
boolean1 = StringUtils.isAlpha("#f*x")
stringArray1 = StringUtils.stripAll(stringArray0)
string0 = StringUtils.swapCase("boolean")
string1 = StringUtils.right("boolean", 0)
string2 = "pRMP5nInL9W<"
result = oracle_replaceEach(StringUtils, "pRMP5nInL9W<", stringArray1, stringArray0)
__record_result__('test3281', 'PASSING', result)

# Test 3590
# --- translated method: test3590 ---
string0 = "#x"
boolean0 = StringUtils.equals("#x", "#x")
int0 = StringUtils.countMatches("Ww00b)Fi4q4i!Pk.>dE", "#x")
stringArray0 = StringUtils.splitByCharacterType("#x")
boolean1 = StringUtils.isAlpha("#x")
stringArray1 = StringUtils.stripAll(stringArray0)
string1 = StringUtils.right("boolean", 0)
result = oracle_replaceEach(StringUtils, "#x", stringArray1, stringArray0)
__record_result__('test3590', 'PASSING', result)

# Test 1488
# --- translated method: test1488 ---
boolean0 = StringUtils.equals("#f*x", "#f*x")
int0 = StringUtils.countMatches("Ww00b)Fi4q4i!Pk.>dE", "#f*x")
stringArray0 = StringUtils.splitByCharacterType("#f*x")
boolean1 = StringUtils.isAlpha("#f*x")
stringArray1 = StringUtils.stripAll(stringArray0)
string0 = StringUtils.swapCase("boolean")
string1 = StringUtils.right("boolean", 0)
result = oracle_replaceEach(StringUtils, "pRMP5nInL9W<", stringArray1, stringArray0)
__record_result__('test1488', 'PASSING', result)

# Test 3620
# --- translated method: test3620 ---
priorityQueue0 = PriorityQueue()
boolean0 = priorityQueue0.add("C")
string1 = StringUtils.defaultString("java.lang.String@0000000001")
treeSet0 = TreeSet()
iterator0 = treeSet0.iterator()
string2 = "DO#As]JSB*95?k#>qB"
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "C"
stringArray0[1] = "java.endorsed.dirs"
stringArray0[2] = "java.lang.String@0000000001"
stringArray0[3] = "DO#As]JSB*95?k#>qB"
stringArray0[4] = "#"
result = oracle_replaceEach(StringUtils, "+6#70dDw}$", stringArray0, stringArray0)
__record_result__('test3620', 'PASSING', result)

# Test 2626
# --- translated method: test2626 ---
string0 = "C"
priorityQueue0 = PriorityQueue()
boolean0 = priorityQueue0.add("C")
string1 = "#"
string3 = StringUtils.defaultString("java.lang.String@0000000001")
treeSet0 = TreeSet()
iterator0 = treeSet0.iterator()
string4 = priorityQueue0.remove()
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "C"
stringArray0[1] = "java.endorsed.dirs"
stringArray0[2] = "java.lang.String@0000000001"
stringArray0[3] = "DO#As]JSB*95?k#>qB"
stringArray0[4] = "#"
result = oracle_replaceEach(StringUtils, "+6#70dDw}$", stringArray0, stringArray0)
__record_result__('test2626', 'PASSING', result)

# Test 3834
# --- translated method: test3834 ---
string0 = ""
string1 = StringUtils.replace("", "", "")
boolean0 = StringUtils.isEmpty("")
treeSet0 = TreeSet()
boolean1 = treeSet0.add("normalize")
priorityQueue0 = PriorityQueue(JObject(treeSet0, SortedSet))
boolean2 = priorityQueue0.add("")
string3 = StringUtils.defaultString("R=1:(-SR")
iterator0 = treeSet0.iterator()
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = ""
stringArray0[1] = "DO#As]JSB*95?k#>qB"
stringArray0[2] = ""
stringArray0[3] = "R=1:(-SR"
stringArray0[4] = "normalize"
stringArray0[5] = ""
stringArray0[6] = "java.vm.version"
stringArray0[7] = "R=1:(-SR"
stringArray0[8] = "normalize"
result = oracle_replaceEach(StringUtils, "DO#As]JSB*95?k#>qB", stringArray0, stringArray0)
__record_result__('test3834', 'PASSING', result)

# Test 2490
# --- translated method: test2490 ---
string0 = "C"
priorityQueue0 = PriorityQueue()
boolean0 = priorityQueue0.add("C")
string2 = StringUtils.defaultString("java.lang.String@0000000001")
treeSet0 = TreeSet()
iterator0 = treeSet0.iterator()
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "C"
stringArray0[1] = "java.endorsed.dirs"
stringArray0[2] = "java.lang.String@0000000001"
stringArray0[3] = "DO#As]JSB*95?k#>qB"
stringArray0[4] = "#"
result = oracle_replaceEach(StringUtils, "+6#70dDw}$", stringArray0, stringArray0)
__record_result__('test2490', 'PASSING', result)

# Test 15
# --- translated method: test15 ---
stringArray0 = JArray(JClass("java.lang.String"))(0)
result = oracle_replaceEach(StringUtils, "", stringArray0, stringArray0)
__record_result__('test15', 'PASSING', result)

# Test 609
# --- translated method: test609 ---
string1 = StringUtils.defaultString("NoSuchMethodException occurred during 1.6 backcompat cHde")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "NoSuchMethodException occurred during 1.6 backcompat cHde"
stringArray0[1] = string0
stringArray0[2] = "NoSuchMethodException occurred during 1.6 backcompat cHde"
result = oracle_replaceEach(StringUtils, "GX/+ bmDnj)f`Ty", stringArray0, stringArray0)
__record_result__('test609', 'PASSING', result)

# Test 1834
# --- translated method: test1834 ---
string0 = StringUtils.upperCase("[I-pr)^~ b")
string1 = StringUtils.upperCase("[I-PR)^~ B")
string2 = StringUtils.replace("[I-pr)^~ b", "[I-pr)^~ b", "|]&VLS$9s6k5]5k[", (-2792))
string3 = StringUtils.substringBefore("4.1", "[I-PR)^~ B")
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = "[I-pr)^~ b"
stringArray0[1] = "uKIY0"
stringArray0[2] = "uKIY0"
stringArray0[3] = "tL<AVLNj^"
stringArray0[4] = "&a~KB%d{$HV|eS:"
stringArray0[5] = "tL<AVLNj^"
stringArray0[6] = "uKIY0"
result = oracle_replaceEach(StringUtils, "uKIY0", stringArray0, stringArray0)
__record_result__('test1834', 'PASSING', result)

# Test 1768
# --- translated method: test1768 ---
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = "The character must not be None"
stringArray0[1] = "The character must not be None"
stringArray0[2] = "The character must not be None"
stringArray0[3] = "The character must not be None"
stringArray0[4] = "The character must not be None"
stringArray0[5] = "The character must not be None"
stringArray0[6] = "The character must not be None"
result = oracle_replaceEach(StringUtils, "The character must not be None", stringArray0, stringArray0)
__record_result__('test1768', 'PASSING', result)

# Test 1665
# --- translated method: test1665 ---
stringArray0 = StringUtils.split("")
string0 = StringUtils.strip("", "")
string1 = StringUtils.replaceEachRepeatedly("", stringArray0, stringArray0)
string2 = StringUtils.replaceEach("", stringArray0, stringArray0)
stringArray1 = StringUtils.split("J^mG.wVkA'8Sj0_k", "", 1413)
string3 = StringUtils.removeStart("/;80b q.", "byte")
string4 = StringUtils.remove("", "/;80b q.")
string5 = StringUtils.abbreviate("JKG:", (-3977), 49)
result = oracle_replaceEach(StringUtils, "JKG:", stringArray0, stringArray1)
__record_result__('test1665', 'PASSING', result)

# Test 1269
# --- translated method: test1269 ---
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = "The character must not be None"
stringArray0[1] = "The character must not be None"
stringArray0[2] = "The character must not be None"
stringArray0[3] = "The character must not be None"
stringArray0[4] = "The character must not be None"
stringArray0[5] = "The character must not be None"
stringArray0[6] = "The character must not be None"
result = oracle_replaceEach(StringUtils, "The character must not be None", stringArray0, stringArray0)
__record_result__('test1269', 'PASSING', result)

# Test 1928
# --- translated method: test1928 ---
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "yHR|vvpT*v&g("
stringArray0[1] = "yHR|vvpT*v&g("
stringArray0[2] = "yHR|vvpT*v&g("
result = oracle_replaceEach(StringUtils, "yHR|vvpT*v&g(", stringArray0, stringArray0)
__record_result__('test1928', 'PASSING', result)

# Test 97
# --- translated method: test97 ---
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = "The character must not be None"
stringArray0[1] = "The character must not be None"
stringArray0[2] = "The character must not be None"
stringArray0[3] = "The character must not be None"
stringArray0[4] = "The character must not be None"
stringArray0[5] = "The character must not be None"
stringArray0[6] = "The character must not be None"
result = oracle_replaceEach(StringUtils, "The character must not be None", stringArray0, stringArray0)
__record_result__('test97', 'PASSING', result)

# Test 1621
# --- translated method: test1621_dup1 ---
stringArray0 = StringUtils.split("ClassNotFoundException occurred during 1.6 backcompat code")
string0 = StringUtils.strip("ClassNotFoundException occurred during 1.6 backcompat code", "ClassNotFoundException occurred during 1.6 backcompat code")
string1 = StringUtils.replaceEachRepeatedly("", stringArray0, stringArray0)
result = oracle_replaceEach(StringUtils, "", stringArray0, stringArray0)
__record_result__('test1621', 'PASSING', result)

# Test 1625
# --- translated method: test1625 ---
boolean0 = StringUtils.equals("", "0")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = ""
stringArray0[1] = "timetolive of "
stringArray0[2] = "timetolive of "
stringArray0[3] = "PRnX3nYyAQ6JCeZfQ"
stringArray0[4] = ""
stringArray0[5] = "timetolive of "
stringArray0[6] = "timetolive of "
stringArray0[7] = "timetolive of "
stringArray0[8] = "timetolive of "
result = oracle_replaceEach(StringUtils, "timetolive of ", stringArray0, stringArray0)
__record_result__('test1625', 'PASSING', result)

# Test 923
# --- translated method: test923 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[2] = "htByR6j}vt"
string0 = "9D@w98+"
result = oracle_replaceEach(StringUtils, "9D@w98+", stringArray0, stringArray0)
__record_result__('test923', 'PASSING', result)
