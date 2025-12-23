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

# === ORACLE MICRO-SKELETON (LLM: fill ONLY the marked spots) =================

# ==============================================================================

# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

from java.util import Iterator
from java.util import PriorityQueue
from java.util import SortedSet
from java.util import TreeSet
#from java.util import HashedSet
#from java.util import LinkedHashedSet
from org.apache.commons.lang3 import StringUtils
from java.io import StringWriter
from java.nio import CharBuffer
from java.util import ArrayDeque
from java.util import Iterator
from java.util import Locale
from java.util import Stack
from java.util import Vector
from org.apache.commons.lang3 import StringUtils
from java.util import ServiceLoader
#from java.util import LinkedHashSet
from java.util import TreeSet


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

__record_result__('testunknown', 'FAILING', '__no_mut_call_found__')
# Test 1908
# --- translated method: test1908 ---
stringArray0 = StringUtils.splitByCharacterType("Cyr5;E")
stringArray1 = StringUtils.splitByCharacterType("org.apache.commons.lang3.StringUtils")
int0 = StringUtils.lastIndexOf("yNL*/", 'U')
string0 = StringUtils.replaceChars("", 'U', '&')
string1 = StringUtils.reverse("[<(")
string2 = StringUtils.substringAfterLast("(<[", "")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 5 vs 13
result = oracle_replaceEach(StringUtils, "bGOT", stringArray0, stringArray1)
__record_result__('test1908', 'FAILING', result)

# Test 1392
# --- translated method: test1392 ---
string0 = StringUtils.stripToEmpty("")
string1 = StringUtils.uncapitalize("")
string2 = StringUtils.substringBetween("", "IQG&", "")
int0 = StringUtils.indexOf(JObject(None, JClass("java.lang.String")), "IQG&")
int1 = StringUtils.countMatches("IQG&", " is less than 0: ")
string3 = StringUtils.overlay("", "e@", (-1454), (-1454))
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = ""
stringArray0[1] = "Windows"
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray0[5] = ""
stringArray0[5] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "Windows", stringArray0, stringArray0)
__record_result__('test1392', 'FAILING', result)

# Test 1359
# --- translated method: test1359 ---
string0 = StringUtils.stripToEmpty("")
string1 = StringUtils.uncapitalize("")
string2 = StringUtils.substringBetween("", "IQG&", "")
int0 = StringUtils.indexOf(JObject(None, JClass("java.lang.String")), "IQG&")
int1 = StringUtils.countMatches("IQG&", " is less than 0: ")
string3 = StringUtils.overlay("", "e@", (-1454), (-1454))
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = ""
stringArray0[1] = "Windows"
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = "Windows"
stringArray0[5] = ""
stringArray0[6] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "Windows", stringArray0, stringArray0)
__record_result__('test1359', 'FAILING', result)

# Test 1534
# --- translated method: test1534 ---
string0 = StringUtils.removeStart("", "")
string1 = StringUtils.center("?V2", 1766)
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "TimeToLive of "
stringArray0[1] = string1
stringArray0[2] = ""
stringArray0[4] = "?V2"
stringArray0[5] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "TimeToLive of ", stringArray0, stringArray0)
__record_result__('test1534', 'FAILING', result)

# Test 1316
# --- translated method: test1316 ---
string0 = StringUtils.defaultIfEmpty("i(uY\"<zn7c|0;c", "gPer%I6UOG.6(y16H")
string1 = StringUtils.mid("gPer%I6UOG.6)5(y16H", (-545), (-545))
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "i(uY\"<zn7c|0;c"
stringArray0[1] = "i(uY\"<zn7c|0;c"
stringArray0[2] = "gPer%I6UOG.6(y16H"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "i(uY\"<zn7c|0;c", stringArray0, stringArray0)
__record_result__('test1316', 'FAILING', result)

# Test 2908
# --- translated method: test2908 ---
string0 = StringUtils.stripToEmpty("")
string1 = StringUtils.uncapitalize("")
string2 = StringUtils.substringBetween("", "IQG&", "")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "?vk]Y11NEZJC"
stringArray0[1] = "("
stringArray0[2] = "?vk]Y11NEZJC"
stringArray0[3] = ""
stringArray0[4] = None
stringArray0[5] = "org.apache.commons.lang3.stringutils"
stringArray0[6] = ""
stringArray0[7] = "?vk]Y11NEZJC"
stringArray0[8] = "("
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "(", stringArray0, stringArray0)
__record_result__('test2908', 'FAILING', result)

# Test 2147
# --- translated method: test2147 ---
string0 = StringUtils.remove("", 'v')
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = ""
stringArray0[1] = "Search and Replace array lengths don't match: O3*R "
string1 = StringUtils.overlay("[L[L", "[L[L", (-2647), (-1675))
stringArray1 = JArray(JClass("java.lang.String"))(8)
stringArray1[0] = "Search and Replace array lengths don't match: O3*R "
stringArray1[1] = "Search and Replace array lengths don't match: O3*R "
stringArray1[2] = "[L[L"
stringArray1[3] = None
stringArray1[4] = "Search and Replace array lengths don't match: O3*R "
stringArray1[5] = ""
stringArray1[6] = "Search and Replace array lengths don't match: O3*R "
stringArray1[7] = None
string3 = StringUtils.substringAfterLast("Search and Replace array lengths don't match: O3*R ", "eY[")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 6 vs 8
result = oracle_replaceEach(StringUtils, "Strings must no* be None", stringArray0, stringArray1)
__record_result__('test2147', 'FAILING', result)

# Test 2732
# --- translated method: test2732 ---
string0 = StringUtils.mid("gPer%I6UOG.6)5(y16H", (-545), (-545))
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "}XNT&/4S5{.sj"
stringArray0[1] = "}XNT&/4S5{.sj"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "}XNT&/4S5{.sj", stringArray0, stringArray0)
__record_result__('test2732', 'FAILING', result)

# Test 2330
# --- translated method: test2330 ---
stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("AYnA6+MFJ", "L", 65)
string0 = StringUtils.trimToNull("H 1H$&vGgme*&,,yLw")
stringArray1 = JArray(JClass("java.lang.String"))(5)
stringArray1[0] = "AYnA6+MFJ"
stringArray1[2] = "H 1H$&vGgme*&,,yLw"
stringArray1[3] = "il"
stringArray1[4] = " "
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "il", stringArray1, stringArray1)
__record_result__('test2330', 'FAILING', result)

# Test 2551
# --- translated method: test2551 ---
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = "IllegalAccessException occurred during 1.6 backcompat code"
stringArray0[1] = "IllegalAccessException occurred during 1.6 backcompat code"
stringArray0[2] = "os/2"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "IllegalAccessException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test2551', 'FAILING', result)

# Test 1859
# --- translated method: test1859 ---
string0 = StringUtils.defaultIfEmpty("i(uY\"<zn7c|0;c", "gPer%I6UOG.6(y16H")
string1 = StringUtils.mid("gPer%I6UOG.6)5(y16H", (-545), (-545))
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "i(uY\"<zn7c|0;c"
stringArray0[1] = "i(uY\"<zn7c|0;c"
stringArray0[2] = "gPer%I6UOG.6(y16H"
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[0] = ""
stringArray1[1] = "g,p"
stringArray1[2] = "i(uY\"<zn7c|0;c"
stringArray1[3] = "?y=n@q#t7idd6^&e"
string2 = "!/\\bTzkcjZrO-MA2Gp"
stringArray1[4] = "!/\bTzkcjZrO-MA2Gp"
stringArray1[5] = ""
stringArray1[6] = ""
stringArray1[7] = ""
stringArray1[8] = "(_B0"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 9 vs 5
result = oracle_replaceEach(StringUtils, "(_B0", stringArray1, stringArray0)
__record_result__('test1859', 'FAILING', result)

# Test 9
# --- translated method: test9 ---
string0 = StringUtils.stripToEmpty("")
string1 = StringUtils.uncapitalize("")
string2 = StringUtils.substringBetween("", "IQG&", "")
int0 = StringUtils.indexOf(JObject(None, JClass("java.lang.String")), "IQG&")
int1 = StringUtils.countMatches("IQG&", " is less than 0: ")
string3 = StringUtils.overlay("", "e@", (-1454), (-1454))
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = ""
stringArray0[1] = "Windows"
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = "Windows"
stringArray0[5] = ""
stringArray0[6] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "Windows", stringArray0, stringArray0)
__record_result__('test9', 'FAILING', result)

# Test 3
# --- translated method: test3 ---
string0 = StringUtils.stripToEmpty("")
string1 = StringUtils.uncapitalize("")
string2 = StringUtils.substringBetween("", "IQG&", "")
int0 = StringUtils.indexOf(JObject(None, JClass("java.lang.String")), "IQG&")
int1 = StringUtils.countMatches("IQG&", " is less than 0: ")
string3 = StringUtils.overlay("", "e@", (-1454), (-1454))
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = ""
stringArray0[1] = "Windows"
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray0[5] = ""
stringArray0[5] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "Windows", stringArray0, stringArray0)
__record_result__('test3', 'FAILING', result)

# Test 560
# --- translated method: test560 ---
string0 = StringUtils.stripToEmpty("")
string1 = StringUtils.uncapitalize("")
string2 = StringUtils.substringBetween("", "IQG&", "")
int0 = StringUtils.indexOf("", JObject(None, JClass("java.lang.String")))
int1 = StringUtils.countMatches(JObject(None, JClass("java.lang.String")), "")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = None
stringArray0[1] = "5JV@,IQMQs"
stringArray0[2] = "   "
stringArray0[3] = "5JV@,IQMQs"
stringArray0[4] = ""
stringArray0[5] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "   ", stringArray0, stringArray0)
__record_result__('test560', 'FAILING', result)

# Test 1131
# --- translated method: test1131 ---
string0 = StringUtils.stripToEmpty("")
string1 = StringUtils.uncapitalize("")
string2 = StringUtils.substringBetween("", "IQG&", "")
int0 = StringUtils.indexOf(JObject(None, JClass("java.lang.String")), "IQG&")
int1 = StringUtils.countMatches("IQG&", " is less than 0: ")
string3 = StringUtils.overlay("", "e@", (-1454), (-1454))
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = ""
stringArray0[1] = "Windows"
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = "Windows"
stringArray0[5] = ""
stringArray0[6] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "Windows", stringArray0, stringArray0)
__record_result__('test1131', 'FAILING', result)

# Test 774
# --- translated method: test774 ---
string0 = StringUtils.defaultIfEmpty("i(uY\"<zn7c|0;c", "gPer%I6UOG.6(y16H")
string1 = StringUtils.mid("gPer%I6UOG.6)5(y16H", (-545), (-545))
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[1] = "i(uY\"<zn7c|0;c"
stringArray0[2] = "gPer%I6UOG.6(y16H"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "i(uY\"<zn7c|0;c", stringArray0, stringArray0)
__record_result__('test774', 'FAILING', result)

# Test 1613
# --- translated method: test1613 ---
string0 = StringUtils.removeStart("", "")
string1 = StringUtils.center("?V2", 1766)
stringArray0 = JArray(JClass("java.lang.String"))(24)
stringArray0[0] = "TimeToLive of "
stringArray0[1] = string1
stringArray0[2] = ""
stringArray0[4] = "?V2"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "?V2", stringArray0, stringArray0)
__record_result__('test1613', 'FAILING', result)

# Test 1386
# --- translated method: test1386 ---
string0 = StringUtils.defaultIfEmpty("i(uY\"<zn7c|0;c", "gPer%I6UOG.6(y16H")
string1 = StringUtils.substringBetween("i(uY\"<zn7c|0;c", "i(uY\"<zn7c|0;c", "defects4j.instrumentation.enabled")
int0 = StringUtils.indexOf("i(uY\"<zn7c|0;c", "defects4j.instrumentation.enabled")
int1 = StringUtils.countMatches("G)YI\"uB*Q6Gd%", JObject(None, JClass("java.lang.String")))
string2 = StringUtils.overlay("i(uY\"<zn7c|0;c", "G)YI\"uB*Q6Gd%", (-1), (-1))
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "G)YI\"uB*Q6Gd%i(uY\"<zn7c|0;c"
stringArray0[1] = "g&'!o.\"Q6c-+PJ!@m]*"
stringArray0[2] = "defects4j.instrumentation.enabled"
stringArray0[3] = "user.country"
stringArray0[4] = "G)YI\"uB*Q6Gd%"
stringArray0[5] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "g&'!o.\"Q6c-+PJ!@m]*", stringArray0, stringArray0)
__record_result__('test1386', 'FAILING', result)

# Test 21
# --- translated method: test21 ---
string0 = StringUtils.defaultIfEmpty("i(uY\"<zn7c|0;c", "gPer%I6UOG.6(y16H")
string1 = StringUtils.mid("gPer%I6UOG.6)5(y16H", (-545), (-545))
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "i(uY\"<zn7c|0;c"
stringArray0[1] = "i(uY\"<zn7c|0;c"
stringArray0[2] = "gPer%I6UOG.6(y16H"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "i(uY\"<zn7c|0;c", stringArray0, stringArray0)
__record_result__('test21', 'FAILING', result)

# Test 455
# --- translated method: test455 ---
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = ""
stringArray0[1] = ""
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray0[5] = "Od`x*jq43Bs"
int0 = StringUtils.lastIndexOfAny("", stringArray0)
string0 = StringUtils.overlay(JObject("The stripAccentsJObject(method is not supported until Java 1.6", JClass("java.lang.String")), JObject("SecurityException occurred during 1.6 backcompat code", JClass("java.lang.String")), 0, 0)
boolean0 = StringUtils.isAlpha("<C^bX")
string1 = StringUtils.substringAfterLast("", "SecurityException occurred during 1.6 backcompat code")
stringArray1 = JArray(JClass("java.lang.String"))(8)
stringArray1[0] = "java.awt.graphicsenv"
stringArray1[1] = ""
stringArray1[2] = "<C^bX"
stringArray1[3] = ""
stringArray1[4] = "<C^bX"
stringArray1[5] = JObject("SecurityException occurred during 1.6 backcompat codeThe stripAccentsJObject(method is not supported until Java 1.6", JClass("java.lang.String"))
stringArray1[6] = JObject("SecurityException occurred during 1.6 backcompat codeThe stripAccentsJObject(method is not supported until Java 1.6", JClass("java.lang.String"))
stringArray1[7] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 6 vs 8
result = oracle_replaceEach(StringUtils, JObject("SecurityException occurred during 1.6 backcompat codeThe stripAccentsJObject(method is not supported until Java 1.6", JClass("java.lang.String")), stringArray0, stringArray1)
__record_result__('test455', 'FAILING', result)

# Test 3
# --- translated method: test3_dup1 ---
string0 = StringUtils.stripToEmpty("")
string1 = StringUtils.uncapitalize("")
string2 = StringUtils.substringBetween("", "IQG&", "")
int0 = StringUtils.indexOf(JObject(None, JClass("java.lang.String")), "IQG&")
int1 = StringUtils.countMatches("IQG&", " is less than 0: ")
string3 = StringUtils.overlay("", "e@", (-1454), (-1454))
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = ""
stringArray0[1] = "Windows"
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray0[5] = ""
stringArray0[5] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "Windows", stringArray0, stringArray0)
__record_result__('test3', 'FAILING', result)

# Test 1633
# --- translated method: test1633 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray0[1] = "TJ"
stringArray0[2] = "TJ"
stringArray0[3] = None
stringArray0[4] = "bV])OZl';$2$l.}!"
stringArray0[5] = "bV])OZl';$2$l.}!"
stringArray0[6] = "TJ"
stringArray0[7] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "bV])OZl';$2$l.}!", stringArray0, stringArray0)
__record_result__('test1633', 'FAILING', result)

# Test 2976
# --- translated method: test2976 ---
string0 = StringUtils.mid("SecurityException occurred during 1.6 backcompat code", (-3356), (-3356))
string1 = StringUtils.chop("SecurityException occurred during 1.6 backcompat code")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = None
stringArray0[1] = "fCLIxil-?T?G~:|2of"
stringArray0[2] = ""
stringArray1 = StringUtils.stripAll(stringArray0, "A`1ak")
stringArray2 = StringUtils.splitByCharacterTypeCamelCase("U7DL{{AyFxI*lA")
boolean0 = StringUtils.isAlphanumericSpace("_pjlmcxgqqxpi'p_e& *orlvi!                               ")
string2 = StringUtils.reverseDelimited("java.vm.name", 'v')
string3 = StringUtils.replaceEach("_pjlmcxgqqxpi'p_e&                               *orlvi! ", stringArray2, stringArray2)
stringArray3 = JArray(JClass("java.lang.String"))(3)
stringArray3[0] = "Index: "
stringArray3[1] = "_pjlmcxgqqxpi'p_e&                               *orlvi! "
stringArray3[2] = "U7DL{{AyFxI*lA"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 3 vs 10
result = oracle_replaceEach(StringUtils, "_pjlmcxgqqxpi'p_e&                               *orlvi! ", stringArray3, stringArray2)
__record_result__('test2976', 'FAILING', result)

# Test 2507
# --- translated method: test2507 ---
boolean0 = StringUtils.containsOnly("", "yNAdI_>43VP?$zPrV=")
int0 = StringUtils.indexOfAny("yNAdI_>43VP?$zPrV=", "qN=6i5")
boolean1 = StringUtils.isWhitespace("yNAdI_>43VP?$zPrV=")
string0 = ""
string1 = StringUtils.defaultString("", "[Defects4J_BugReport_Violation]")
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = ""
stringArray0[1] = "yNAdI_>43VP?$zPrV="
stringArray0[2] = "yNAdI_>43VP?$zPrV="
stringArray0[3] = "qN=6i5"
stringArray0[4] = ""
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[0] = "j}7jqop<gaeormalizer"
stringArray1[1] = "j}7jqop<gaeormalizer"
stringArray1[2] = ""
stringArray1[3] = ""
stringArray1[4] = ""
stringArray1[5] = "qN=6i5"
stringArray1[6] = ""
stringArray1[7] = "[Defects4J_BugReport_Violation]"
stringArray1[8] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 5 vs 9
result = oracle_replaceEach(StringUtils, "qZ:hlU}P", stringArray0, stringArray1)
__record_result__('test2507', 'FAILING', result)


# Test 2246
# --- translated method: test2246 ---
boolean0 = StringUtils.containsOnly(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
int0 = StringUtils.indexOfAny("boolean", "yNAdI_>43VP?$zPrV=")
boolean1 = StringUtils.isWhitespace("qrt6")
string0 = StringUtils.defaultString("[Defects4J_BugReport_Violation]", "boolean")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "[Defects4J_BugReport_Violation]"
stringArray0[1] = "qZ:hlU}P"
stringArray0[2] = "j}7jqop<gaeormalizer"
stringArray0[3] = "4"
stringArray0[4] = "qrt6"
stringArray0[5] = None
stringArray0[6] = "[Defects4J_BugReport_Violation]"
stringArray0[7] = None
stringArray0[8] = "yNAdI_>43VP?$zPrV="
stringArray1 = JArray(JClass("java.lang.String"))(8)
stringArray1[0] = "4"
stringArray1[1] = "[Defects4J_BugReport_Violation]"
stringArray2 = JArray(JClass("java.lang.String"))(1)
stringArray2[0] = "apBXvK"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 8 vs 1
result = oracle_replaceEach(StringUtils, "apBXvK", stringArray1, stringArray2)
__record_result__('test2246', 'FAILING', result)


# Test 2288
# --- translated method: test2288 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test2288', 'FAILING', result)

# Test 2482
# --- translated method: test2482 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
boolean0 = StringUtils.isNotEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[2] = "lzMFnC?P"
stringArray0[3] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "lzMFnC?P", stringArray0, stringArray0)
__record_result__('test2482', 'FAILING', result)

# Test 2634
# --- translated method: test2634 ---
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4")
string0 = StringUtils.lowerCase("vOqT!")
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[1] = "voqt!"
string1 = StringUtils.replaceEachRepeatedly("voqt!", stringArray0, stringArray0)
int0 = StringUtils.countMatches("Nsn&h", "4")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "voqt!", stringArray1, stringArray1)
__record_result__('test2634', 'FAILING', result)

# Test 2814
# --- translated method: test2814 ---
int0 = (-3356)
string0 = StringUtils.uncapitalize("A`1ak")
string1 = StringUtils.chop("SecurityException occurred during 1.6 backcompat code")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray1 = StringUtils.stripAll(stringArray0, "gm#dfM")
stringArray2 = StringUtils.splitByCharacterTypeCamelCase("org.apache.commons.lang3.ClassUtils")
boolean0 = StringUtils.isAlphanumericSpace("A`1ak")
char0 = 'v'
string2 = StringUtils.reverseDelimited("The String must not be empty", 'v')
string3 = "$qwxB5g2_R?n?"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 11 vs 3
result = oracle_replaceEach(StringUtils, "$qwxB5g2_R?n?", stringArray2, stringArray0)
__record_result__('test2814', 'FAILING', result)

# Test 1937
# --- translated method: test1937 ---
string0 = "x=4*d"
stringArray0 = StringUtils.splitByCharacterType("x=4*d")
string1 = StringUtils.getCommonPrefix(stringArray0)
stringArray1 = JArray(JClass("java.lang.String"))(13)
stringArray1[0] = "java.text.Normalizer$Form"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 5 vs 13
result = oracle_replaceEach(StringUtils, "java.text.Normalizer$Form", stringArray0, stringArray1)
__record_result__('test1937', 'FAILING', result)

# Test 1607
# --- translated method: test1607 ---
boolean0 = StringUtils.containsOnly(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
int0 = StringUtils.indexOfAny("boolean", "yNAdI_>43VP?$zPrV=")
boolean1 = StringUtils.isWhitespace("qrt6")
string0 = StringUtils.defaultString("[Defects4J_BugReport_Violation]", "r,{w/NxSBBIAzPC")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "[Defects4J_BugReport_Violation]"
stringArray0[1] = "qZ:hlU}P"
stringArray0[2] = "j}7jqop<gaeormalizer"
stringArray0[3] = "4"
stringArray0[4] = "qrt6"
stringArray0[5] = None
stringArray0[6] = "r,{w/NxSBBIAzPC"
stringArray0[7] = None
stringArray0[8] = "yNAdI_>43VP?$zPrV="
stringArray1 = JArray(JClass("java.lang.String"))(8)
stringArray1[0] = "4"
stringArray1[1] = "r,{w/NxSBBIAzPC"
stringArray1[2] = "defects4j.instrumentation.enabled"
stringArray1[3] = "4"
stringArray1[4] = "qrt6"
stringArray1[5] = "qN=6s:"
stringArray1[6] = "4"
string1 = "icFx,yRoF4qaZ*:"
stringArray1[7] = "icFx,yRoF4qaZ*:"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 9 vs 8
result = oracle_replaceEach(StringUtils, "r,{w/NxSBBIAzPC", stringArray0, stringArray1)
__record_result__('test1607', 'FAILING', result)

# Test 1142
# --- translated method: test1142 ---
boolean0 = StringUtils.containsOnly("", "yNAdI_>43VP?$zPrV=")
int0 = StringUtils.indexOfAny("yNAdI_>43VP?$zPrV=", "qN=6s:")
boolean1 = StringUtils.isWhitespace("yNAdI_>43VP?$zPrV=")
string0 = StringUtils.defaultString("", "[Defects4J_BugReport_Violation]")
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = ""
stringArray0[1] = "yNAdI_>43VP?$zPrV="
stringArray0[2] = "yNAdI_>43VP?$zPrV="
stringArray0[3] = "qN=6s:"
stringArray0[4] = ""
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[0] = "j}7jqop<gaeormalizer"
stringArray1[1] = "j}7jqop<gaeormalizer"
stringArray1[2] = ""
stringArray1[3] = ""
stringArray1[4] = ""
stringArray1[5] = "qN=6s:"
stringArray1[6] = ""
stringArray1[7] = "[Defects4J_BugReport_Violation]"
stringArray1[8] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 5 vs 9
result = oracle_replaceEach(StringUtils, "qZ:hlU}P", stringArray0, stringArray1)
__record_result__('test1142', 'FAILING', result)

# Test 1565
# --- translated method: test1565 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test1565', 'FAILING', result)

# Test 3414
# --- translated method: test3414 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test3414', 'FAILING', result)

# Test 2287
# --- translated method: test2287 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = "..."
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "...", stringArray0, stringArray0)
__record_result__('test2287', 'FAILING', result)

# Test 3398
# --- translated method: test3398 ---
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string0 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test3398', 'FAILING', result)

# Test 2134
# --- translated method: test2134 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "lzMFnC?P", stringArray0, stringArray0)
__record_result__('test2134', 'FAILING', result)

# Test 24
# --- translated method: test24 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
boolean0 = StringUtils.isNotEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[2] = "lzMFnC?P"
stringArray0[3] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "lzMFnC?P", stringArray0, stringArray0)
__record_result__('test24', 'FAILING', result)

# Test 3213
# --- translated method: test3213 ---
string0 = StringUtils.defaultString("m2KKM:2&m5U", "F$3nm^uk+lWWBMAz")
string1 = StringUtils.right("IllegalAccessException occurred during 1.6 backcompat code", (-2533))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = ""
stringArray0[1] = ""
stringArray0[2] = "F$3nm^uk+lWWBMAz"
stringArray0[3] = "IllegalAccessException occurred during 1.6 backcompat code"
stringArray0[4] = "IllegalAccessException occurred during 1.6 backcompat code"
stringArray0[5] = "F$3nm^uk+lWWBMAz"
stringArray0[6] = "F$3nm^uk+lWWBMAz"
stringArray0[7] = "`+[M"
stringArray1 = JArray(JClass("java.lang.String"))(1)
stringArray1[0] = "m2KKM:2&m5U"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 8 vs 1
result = oracle_replaceEach(StringUtils, "F$3nm^uk+lWWBMAz", stringArray0, stringArray1)
__record_result__('test3213', 'FAILING', result)

# Test 1736
# --- translated method: test1736 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test1736', 'FAILING', result)

# Test 2884
# --- translated method: test2884 ---
stringArray0 = JArray(JClass("java.lang.String"))(10)
stringArray0[4] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[5] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test2884', 'FAILING', result)

# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
#int0 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test18', 'FAILING', result)

# Test 1527
# --- translated method: test1527 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.defaultString("+)", "1x\u0000")
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray1 = JArray(JClass("java.lang.String"))(8)
stringArray1[0] = "1x\u0000"
stringArray1[1] = ",^/k"
stringArray1[2] = "+)"
stringArray1[3] = "+)"
stringArray1[4] = "1x\u0000"
stringArray1[5] = "+)"
stringArray1[6] = "1x\u0000"
stringArray1[7] = "1x\u0000"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 4 vs 8
result = oracle_replaceEach(StringUtils, "+)", stringArray0, stringArray1)
__record_result__('test1527', 'FAILING', result)

# Test 900
# --- translated method: test900 ---
int0 = StringUtils.lastIndexOf(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")), (-1233))
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
string0 = StringUtils.defaultString(JObject(None, JClass("java.lang.String")), "+7 Z,W6b")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "+7 Z,W6b"
int1 = StringUtils.countMatches("kDh8L", "TG<52NMz?")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "+7 Z,W6b", stringArray0, stringArray0)
__record_result__('test900', 'FAILING', result)

# Test 1013
# --- translated method: test1013 ---
string0 = StringUtils.trimToNull("ZG]'d=3w!G4~cQ.")
stringArray0 = JArray(JClass("java.lang.String"))(23)
stringArray0[0] = "<z)akpRvuq-/;"
stringArray0[1] = "ZG]'d=3w!G4~cQ."
stringArray0[2] = "<z)akpRvuq-/;"
stringArray0[3] = "ZG]'d=3w!G4~cQ."
stringArray0[0] = "ZG]'d=3w!G4~cQ."
stringArray0[5] = "ZG]'d=3w!G4~cQ."
stringArray0[6] = ""
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "<z)akpRvuq-/;", stringArray0, stringArray0)
__record_result__('test1013', 'FAILING', result)

# Test 315
# --- translated method: test315 ---
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4")
string0 = StringUtils.lowerCase("vOqT!")
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[1] = "voqt!"
string1 = StringUtils.replaceEachRepeatedly("voqt!", stringArray0, stringArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "voqt!", stringArray1, stringArray1)
__record_result__('test315', 'FAILING', result)

# Test 723
# --- translated method: test723 ---
string0 = StringUtils.defaultString("C=", "R")
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "C="
stringArray0[1] = "C="
stringArray0[2] = "R"
stringArray0[3] = "R"
stringArray0[4] = "R"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "C=", stringArray0, stringArray0)
__record_result__('test723', 'FAILING', result)

# Test 1089
# --- translated method: test1089 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
boolean0 = StringUtils.isNotEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[2] = "lzMFnC?P"
stringArray0[3] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "lzMFnC?P", stringArray0, stringArray0)
__record_result__('test1089', 'FAILING', result)

# Test 1446
# --- translated method: test1446 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[5] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test1446', 'FAILING', result)

# Test 140
# --- translated method: test140 ---
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.defaultString(JObject(None, JClass("java.lang.String")), "x4")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "[Defects4J_BugReport_Violation]"
stringArray0[1] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "[Defects4J_BugReport_Violation]", stringArray0, stringArray0)
__record_result__('test140', 'FAILING', result)

# Test 680
# --- translated method: test680 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
string0 = StringUtils.defaultString(JObject(None, JClass("java.lang.String")), "x4")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[1] = None
string1 = "Q2lV\\"
int1 = StringUtils.countMatches(stringArray0[0], "Q2lV")
string2 = "x69/X\\z6"
stringArray1 = JArray(JClass("java.lang.String"))(2)
stringArray1[0] = "x4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 6 vs 2
result = oracle_replaceEach(StringUtils, "Q2lV", stringArray0, stringArray1)
__record_result__('test680', 'FAILING', result)

# Test 39
# --- translated method: test39 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
objectArray0 = JArray(JClass("java.lang.Object"))(7)
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "6backcompatcode"
stringArray0[4] = "6 backcompat code"
stringArray0[5] = "Minimum abbreviation width is 4"
stringArray0[6] = "6backcompatcode"
stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
stringArray0[8] = "Minimum abbreviation width is 4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test39', 'FAILING', result)


# Test 1134
# --- translated method: test1134 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[5] = "lzMFnC?P"
stringArray1 = JArray(JClass("java.lang.String"))(3)
stringArray1[0] = "_cnl`\u0003ye.wrk"
stringArray1[1] = JObject("The stripAccentsJObject(method is not supported until Java 1.6", JClass("java.lang.String"))
stringArray1[2] = "?)HYZ.-a*"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 9 vs 3
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray1)
__record_result__('test1134', 'FAILING', result)


# Test 155
# --- translated method: test155 ---
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4")
string0 = StringUtils.lowerCase("vOqT!")
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[1] = "voqt!"
string1 = StringUtils.replaceEachRepeatedly("voqt!", stringArray0, stringArray0)
int0 = StringUtils.countMatches("Nsn&h", "4")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 1 vs 9
result = oracle_replaceEach(StringUtils, "voqt!", stringArray0, stringArray1)
__record_result__('test155', 'FAILING', result)


# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test18', 'FAILING', result)

# Test 1134
# --- translated method: test1134 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[5] = "lzMFnC?P"
stringArray1 = JArray(JClass("java.lang.String"))(3)
stringArray1[0] = "_cnl`\u0003ye.wrk"
stringArray1[1] = JObject("The stripAccentsJObject(method is not supported until Java 1.6", JClass("java.lang.String"))
stringArray1[2] = "?)HYZ.-a*"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 9 vs 3
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray1)
__record_result__('test1134', 'FAILING', result)

# Test 155
# --- translated method: test155 ---
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4")
string0 = StringUtils.lowerCase("vOqT!")
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[1] = "voqt!"
string1 = StringUtils.replaceEachRepeatedly("voqt!", stringArray0, stringArray0)
int0 = StringUtils.countMatches("Nsn&h", "4")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 1 vs 9
result = oracle_replaceEach(StringUtils, "voqt!", stringArray0, stringArray1)
__record_result__('test155', 'FAILING', result)

# Test 18
# --- translated method: test18_dup1 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test18', 'FAILING', result)

# Test 4714
# --- translated method: test4714 ---
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[5] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test4714', 'FAILING', result)

# Test 3260
# --- translated method: test3260 ---
stringArray0 = JArray(JClass("java.lang.String"))(11)
stringArray0[0] = ", Length: "
stringArray0[1] = ", Length: "
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, ", Length: ", stringArray0, stringArray0)
__record_result__('test3260', 'FAILING', result)

# Test 5382
# --- translated method: test5382 ---
stringArray0 = JArray(JClass("java.lang.String"))(5)
stringArray0[0] = "4nr"
stringArray1 = JArray(JClass("java.lang.String"))(5)
stringArray1[0] = "4nr"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "4nr", stringArray0, stringArray1)
__record_result__('test5382', 'FAILING', result)

# Test 3823
# --- translated method: test3823 ---
string0 = "jav/.vesion"
string1 = StringUtils.replaceChars("jav/.vesion", "jav/.vesion", "ode")
string2 = "uqEM,TmiSbhm)G;N#"
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "jav/.vesion"
stringArray0[1] = "ode"
stringArray0[2] = "jav/.vesion"
stringArray0[3] = "ode"
stringArray0[3] = "jav/.vesion"
stringArray0[5] = "odee"
stringArray1 = JArray(JClass("java.lang.String"))(1)
stringArray1[0] = "jav/.vesion"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 6 vs 1
result = oracle_replaceEach(StringUtils, "uqEM,TmiSbhm)G;N#", stringArray0, stringArray1)
__record_result__('test3823', 'FAILING', result)


# Test 3132
# --- translated method: test3132 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.INDEX_NOT_FOUND
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[4] = "6 backcompat code"
stringArray0[5] = "Minimum abbreviation width is 4"
stringArray0[23] = "6backcompatcode"
stringArray0[6] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
stringArray0[8] = "Minimum abbreviation width is 4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test3132', 'FAILING', result)


# Test 3132
# --- translated method: test3132 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.INDEX_NOT_FOUND
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[4] = "6 backcompat code"
stringArray0[5] = "Minimum abbreviation width is 4"
stringArray0[23] = "6backcompatcode"
stringArray0[6] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
stringArray0[8] = "Minimum abbreviation width is 4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test3132', 'FAILING', result)


# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test18', 'FAILING', result)

# Test 12
# --- translated method: test12 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray0[1] = "TJ"
stringArray0[2] = "TJ"
stringArray0[3] = None
stringArray0[4] = "bV])OZl';$2$l.}!"
stringArray0[5] = "bV])OZl';$2$l.}!"
stringArray0[6] = "TJ"
stringArray0[7] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "bV])OZl';$2$l.}!", stringArray0, stringArray0)
__record_result__('test12', 'FAILING', result)


# Test 2680
# --- translated method: test2680 ---
stringArray0 = JArray(JClass("java.lang.String"))(2)
stringArray0[0] = "4nr"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "4nr", stringArray0, stringArray0)
__record_result__('test2680', 'FAILING', result)

# Test 18
# --- translated method: test18_dup2 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test18', 'FAILING', result)

# Test 2680
# --- translated method: test2680 ---
stringArray0 = JArray(JClass("java.lang.String"))(2)
stringArray0[0] = "4nr"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "4nr", stringArray0, stringArray0)
__record_result__('test2680', 'FAILING', result)

# Test 2289
# --- translated method: test2289 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[5] = "lzMFnC?P"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test2289', 'FAILING', result)

# Test 3084
# --- translated method: test3084 ---
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "Nxg$Ac6"
stringArray0[1] = "Nxg$Ac6"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "Nxg$Ac6", stringArray0, stringArray0)
__record_result__('test3084', 'FAILING', result)

# Test 3882
# --- translated method: test3882 ---
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string0 = StringUtils.defaultString(JObject(None, JClass("java.lang.String")), "x4")
stringArray0 = JArray(JClass("java.lang.String"))(6)
stringArray0[0] = "[Defects4J_BugReport_Violation]"
stringArray0[1] = None
stringArray0[2] = "x4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "x4", stringArray0, stringArray0)
__record_result__('test3882', 'FAILING', result)

# Test 4551
# --- translated method: test4551 ---
stringArray0 = JArray(JClass("java.lang.String"))(13)
stringArray0[0] = "defects4j.instr)mentation.enabled"
stringArray0[1] = "defects4j.instr)mentation.enabled"
stringArray0[2] = "defects4j.instr)mentation.enabled"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "defects4j.instr)mentation.enabled", stringArray0, stringArray0)
__record_result__('test4551', 'FAILING', result)

# Test 4324
# --- translated method: test4324 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[8] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[5] = "lzMFnC?P"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test4324', 'FAILING', result)

# Test 5125
# --- translated method: test5125 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "6backcompatcode"
stringArray0[4] = "6 backcompat code"
stringArray0[6] = "6backcompatcode"
stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
stringArray0[8] = "Minimum abbreviation width is 4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test5125', 'FAILING', result)


# Test 3501
# --- translated method: test3501 ---
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test3501', 'FAILING', result)


# Test 4602
# --- translated method: test4602 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(10)
stringArray0[0] = "lzMFnC?P"
stringArray1 = JArray(JClass("java.lang.String"))(4)
stringArray1[0] = "lzMFnC?P"
stringArray1[1] = "lzMFnC?P"
stringArray1[2] = "lzMFnC?P"
stringArray1[3] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 10 vs 4
result = oracle_replaceEach(StringUtils, "lzMFnC?P", stringArray0, stringArray1)
__record_result__('test4602', 'FAILING', result)


# Test 3501
# --- translated method: test3501 ---
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test3501', 'FAILING', result)


# Test 4602
# --- translated method: test4602 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(10)
stringArray0[0] = "lzMFnC?P"
stringArray1 = JArray(JClass("java.lang.String"))(4)
stringArray1[0] = "lzMFnC?P"
stringArray1[1] = "lzMFnC?P"
stringArray1[2] = "lzMFnC?P"
stringArray1[3] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 10 vs 4
result = oracle_replaceEach(StringUtils, "lzMFnC?P", stringArray0, stringArray1)
__record_result__('test4602', 'FAILING', result)

# Test 3501
# --- translated method: test3501 ---
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[7] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test3501', 'FAILING', result)

# Test 4602
# --- translated method: test4602 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(10)
stringArray0[0] = "lzMFnC?P"
stringArray1 = JArray(JClass("java.lang.String"))(4)
stringArray1[0] = "lzMFnC?P"
stringArray1[1] = "lzMFnC?P"
stringArray1[2] = "lzMFnC?P"
stringArray1[3] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 10 vs 4
result = oracle_replaceEach(StringUtils, "lzMFnC?P", stringArray0, stringArray1)
__record_result__('test4602', 'FAILING', result)


# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test18', 'FAILING', result)

# Test 12
# --- translated method: test12 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
##string0 = StringUtils.join(objectArray0, '$', 3198, 0)
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray0[1] = "TJ"
stringArray0[2] = "TJ"
stringArray0[3] = None
stringArray0[4] = "bV])OZl';$2$l.}!"
stringArray0[5] = "bV])OZl';$2$l.}!"
stringArray0[6] = "TJ"
stringArray0[7] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "bV])OZl';$2$l.}!", stringArray0, stringArray0)
__record_result__('test12', 'FAILING', result)

# Test 18
# --- translated method: test18_dup3 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test18', 'FAILING', result)

# Test 2117
# --- translated method: test2117 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test2117', 'FAILING', result)

# Test 4359
# --- translated method: test4359 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray0[1] = "TJ"
stringArray0[2] = "TJ"
stringArray0[3] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "TJ", stringArray0, stringArray0)
__record_result__('test4359', 'FAILING', result)

# Test 3932
# --- translated method: test3932 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[0] = "W"
stringArray0[4] = "W"
stringArray1[2] = "W"
stringArray1[3] = "W"
stringArray1[4] = "W"
stringArray1[5] = "W"
stringArray1[6] = "W"
stringArray1[7] = "W"
stringArray1[8] = "W"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "W", stringArray1, stringArray0)
__record_result__('test3932', 'FAILING', result)

# Test 4006
# --- translated method: test4006 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[0] = "W"
stringArray1[1] = "W"
stringArray1[2] = "W"
stringArray1[3] = "W"
stringArray1[4] = "W"
stringArray1[5] = "W"
stringArray1[6] = "W"
stringArray1[7] = "W"
stringArray1[8] = "W"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "W", stringArray1, stringArray0)
__record_result__('test4006', 'FAILING', result)

# Test 30
# --- translated method: test30 ---
stringArray0 = StringUtils.splitByCharacterTypeCamelCase("4")
string0 = StringUtils.lowerCase("vOqT!")
stringArray1 = JArray(JClass("java.lang.String"))(9)
stringArray1[1] = "voqt!"
string1 = StringUtils.replaceEachRepeatedly("voqt!", stringArray0, stringArray0)
int0 = StringUtils.countMatches("Nsn&h", "4")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "voqt!", stringArray1, stringArray1)
__record_result__('test30', 'FAILING', result)

# Test 4058
# --- translated method: test4058 ---
stringArray0 = JArray(JClass("java.lang.String"))(7)
stringArray0[0] = "K6yNx*T<5FBxP_"
stringArray0[1] = "K6yNx*T<5FBxP_"
stringArray0[2] = "K6yNx*T<5FBxP_"
stringArray0[3] = "K6yNx*T<5FBxP_"
stringArray0[4] = "K"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "K", stringArray0, stringArray0)
__record_result__('test4058', 'FAILING', result)

# Test 4007
# --- translated method: test4007 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
boolean0 = StringUtils.isNotEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[2] = "lzMFnC?P"
stringArray0[3] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "lzMFnC?P", stringArray0, stringArray0)
__record_result__('test4007', 'FAILING', result)

# Test 4298
# --- translated method: test4298 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
boolean0 = StringUtils.isNotEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "lzMFnC?P", stringArray0, stringArray0)
__record_result__('test4298', 'FAILING', result)

# Test 4100
# --- translated method: test4100 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[4] = "6 backcompat code"
stringArray0[5] = "Minimum abbreviation width is 4"
stringArray0[6] = "6backcompatcode"
stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test4100', 'FAILING', result)

# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test18', 'FAILING', result)

# Test 12
# --- translated method: test12 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray0[1] = "TJ"
stringArray0[2] = "TJ"
stringArray0[3] = None
stringArray0[4] = "bV])OZl';$2$l.}!"
stringArray0[5] = "bV])OZl';$2$l.}!"
stringArray0[6] = "TJ"
stringArray0[7] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "bV])OZl';$2$l.}!", stringArray0, stringArray0)
__record_result__('test12', 'FAILING', result)


# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
#int0 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test18', 'FAILING', result)

# Test 12
# --- translated method: test12 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
#string0 = StringUtils.join(objectArray0, '$', 3198, 0)
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray0[1] = "TJ"
stringArray0[2] = "TJ"
stringArray0[3] = None
stringArray0[4] = "bV])OZl';$2$l.}!"
stringArray0[5] = "bV])OZl';$2$l.}!"
stringArray0[6] = "TJ"
stringArray0[7] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "bV])OZl';$2$l.}!", stringArray0, stringArray0)
__record_result__('test12', 'FAILING', result)

# Test 18
# --- translated method: test18_dup4 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
#int0 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test18', 'FAILING', result)

# Test 3061
# --- translated method: test3061 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
stringArray0[5] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test3061', 'FAILING', result)

# Test 5139
# --- translated method: test5139 ---
int0 = StringUtils.lastIndexOf(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")), (-1233))
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(41)
stringArray0[0] = "+7 Z,W6b"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "+7 Z,W6b", stringArray0, stringArray0)
__record_result__('test5139', 'FAILING', result)

# Test 3163
# --- translated method: test3163 ---
int0 = StringUtils.lastIndexOf(JObject(None, JClass("java.lang.String")), JObject(None, JClass("java.lang.String")), (-1233))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "U3Ga_d1RB8&!e;ZyC|g"
stringArray0[1] = "V6spelNX2/]*Q"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "V6spelNX2/]*Q", stringArray0, stringArray0)
__record_result__('test3163', 'FAILING', result)

# Test 4200
# --- translated method: test4200 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
string1 = StringUtils.trimToNull("lzMFnC?P")
string2 = StringUtils.stripStart("M>", " vs .language")
stringArray0 = JArray(JClass("java.lang.String"))(22)
stringArray0[0] = "securityexception occurred during 1.6 backcompat code"
stringArray0[3] = "M>"
stringArray1 = StringUtils.stripAll(stringArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "M>", stringArray0, stringArray1)
__record_result__('test4200', 'FAILING', result)

# Test 5658
# --- translated method: test5658 ---
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string0 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test5658', 'FAILING', result)

# Test 5439
# --- translated method: test5439 ---
int0 = StringUtils.INDEX_NOT_FOUND
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "6backcompatcode"
stringArray0[4] = "6 backcompat code"
stringArray0[5] = "Minimum abbreviation width is 4"
stringArray0[6] = "6backcompatcode"
stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
stringArray0[8] = "Minimum abbreviation width is 4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test5439', 'FAILING', result)

# Test 5800
# --- translated method: test5800 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
string0 = ""
string1 = "Minimum abbreviation width with offset is 7"
stringArray1 = StringUtils.splitByWholeSeparator("Minimum abbreviation width with offset is 7", "Minimum abbreviation width with offset is 7")
string2 = StringUtils.rightPad("", 225)
string3 = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 9 vs 1
result = oracle_replaceEach(StringUtils, "lzMFnC?P", stringArray0, stringArray1)
__record_result__('test5800', 'FAILING', result)


# Test 3771
# --- translated method: test3771 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "6backcompatcode"
stringArray0[5] = "Minimum abbreviation width is 4"
stringArray0[6] = "6backcompatcode"
stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "6backcompatcode", stringArray0, stringArray0)
__record_result__('test3771', 'FAILING', result)

# Test 5538
# --- translated method: test5538 ---
int0 = StringUtils.INDEX_NOT_FOUND
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "6backcompatcode"
stringArray0[4] = "6 backcompat code"
stringArray0[5] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[6] = "6backcompatcode"
stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
stringArray0[8] = "Minimum abbreviation width is 4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test5538', 'FAILING', result)


# Test 5390
# --- translated method: test5390 ---
stringArray0 = JArray(JClass("java.lang.String"))(13)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test5390', 'FAILING', result)

# Test 5881
# --- translated method: test5881 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = "lzMFnC?P"
stringArray0[2] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "lzMFnC?P", stringArray0, stringArray0)
__record_result__('test5881', 'FAILING', result)


# Test 59
# --- translated method: test59 ---
string0 = StringUtils.abbreviate(JObject(None, JClass("java.lang.String")), 32)
#string1 = StringUtils.leftPad(JObject(None, JClass("java.lang.String")), 32, '>')
string2 = StringUtils.upperCase(JObject(None, JClass("java.lang.String")))
boolean0 = StringUtils.isWhitespace(JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = None
stringArray0[1] = None
stringArray0[2] = None
stringArray0[3] = ""
result = oracle_replaceEach(StringUtils, JObject(None, JClass("java.lang.String")), stringArray0, stringArray0)
__record_result__('test59', 'FAILING', result)
string4 = StringUtils.chop(JObject(None, JClass("java.lang.String")))

# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test18', 'FAILING', result)

# Test 12
# --- translated method: test12 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray0[1] = "TJ"
stringArray0[2] = "TJ"
stringArray0[3] = None
stringArray0[4] = "bV])OZl';$2$l.}!"
stringArray0[5] = "bV])OZl';$2$l.}!"
stringArray0[6] = "TJ"
stringArray0[7] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "bV])OZl';$2$l.}!", stringArray0, stringArray0)
__record_result__('test12', 'FAILING', result)

# Test 2101
# --- translated method: test2101 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test2101', 'FAILING', result)

# Test 5800
# --- translated method: test5800 ---
stringArray0 = JArray(JClass("java.lang.String"))(9)
string0 = ""
string1 = "Minimum abbreviation width with offset is 7"
stringArray1 = StringUtils.splitByWholeSeparator("Minimum abbreviation width with offset is 7", "Minimum abbreviation width with offset is 7")
string2 = StringUtils.rightPad("", 225)
string3 = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Search and Replace array lengths don't match: 9 vs 1
result = oracle_replaceEach(StringUtils, "lzMFnC?P", stringArray0, stringArray1)
__record_result__('test5800', 'FAILING', result)

# Test 3771
# --- translated method: test3771 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "6backcompatcode"
stringArray0[5] = "Minimum abbreviation width is 4"
stringArray0[6] = "6backcompatcode"
stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "6backcompatcode", stringArray0, stringArray0)
__record_result__('test3771', 'FAILING', result)

# Test 5538
# --- translated method: test5538 ---
int0 = StringUtils.INDEX_NOT_FOUND
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "6backcompatcode"
stringArray0[4] = "6 backcompat code"
stringArray0[5] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[6] = "6backcompatcode"
stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
stringArray0[8] = "Minimum abbreviation width is 4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test5538', 'FAILING', result)


# Test 5390
# --- translated method: test5390 ---
stringArray0 = JArray(JClass("java.lang.String"))(13)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test5390', 'FAILING', result)

# Test 5881
# --- translated method: test5881 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = "lzMFnC?P"
stringArray0[2] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "lzMFnC?P", stringArray0, stringArray0)
__record_result__('test5881', 'FAILING', result)


# Test 59
# --- translated method: test59 ---
string0 = StringUtils.abbreviate(JObject(None, JClass("java.lang.String")), 32)
#string1 = StringUtils.leftPad(JObject(None, JClass("java.lang.String")), 32, '>')
string2 = StringUtils.upperCase(JObject(None, JClass("java.lang.String")))
boolean0 = StringUtils.isWhitespace(JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = None
stringArray0[1] = None
stringArray0[2] = None
stringArray0[3] = ""
result = oracle_replaceEach(StringUtils, JObject(None, JClass("java.lang.String")), stringArray0, stringArray0)
__record_result__('test59', 'FAILING', result)
string4 = StringUtils.chop(JObject(None, JClass("java.lang.String")))


# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test18', 'FAILING', result)

# Test 12
# --- translated method: test12 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray0[1] = "TJ"
stringArray0[2] = "TJ"
stringArray0[3] = None
stringArray0[4] = "bV])OZl';$2$l.}!"
stringArray0[5] = "bV])OZl';$2$l.}!"
stringArray0[6] = "TJ"
stringArray0[7] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "bV])OZl';$2$l.}!", stringArray0, stringArray0)
__record_result__('test12', 'FAILING', result)

# Test 5538
# --- translated method: test5538 ---
int0 = StringUtils.INDEX_NOT_FOUND
string0 = StringUtils.deleteWhitespace("6 backcompat code")
int1 = StringUtils.length("6 backcompat code")
string1 = StringUtils.substringBeforeLast("Minimum abbreviation width is 4", "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ")
stringArray0 = JArray(JClass("java.lang.String"))(28)
stringArray0[0] = "6 backcompat code"
stringArray0[2] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[16] = "6backcompatcode"
stringArray0[4] = "6 backcompat code"
stringArray0[5] = "wAdX2R%Flx|b;$^>|:9-@&n;XI$w8_L,oUCZ"
stringArray0[6] = "6backcompatcode"
stringArray0[7] = "NoSuchFieldException occurred during 1.R]l7nH#7Z%T>_FQrF>6U]g{"
stringArray0[8] = "Minimum abbreviation width is 4"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "illegalargumentexception occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test5538', 'FAILING', result)


# Test 5390
# --- translated method: test5390 ---
stringArray0 = JArray(JClass("java.lang.String"))(13)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test5390', 'FAILING', result)

# Test 5881
# --- translated method: test5881 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = "lzMFnC?P"
stringArray0[2] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "lzMFnC?P", stringArray0, stringArray0)
__record_result__('test5881', 'FAILING', result)


# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
#int0 = StringUtils.indexOfAnyBut("_pjlmcxgqqxpi'p_e&                           *orlvi!     ", JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test18', 'FAILING', result)

# Test 12
# --- translated method: test12 ---
int0 = StringUtils.lastIndexOf("x4", "x4", 1415)
boolean0 = StringUtils.contains(JObject(None, JClass("java.lang.String")), "x4")
objectArray0 = JArray(JClass("java.lang.Object"))(7)
objectArray0[0] = JObject(None, JClass("java.lang.Object"))
string1 = StringUtils.deleteWhitespace(JObject(None, JClass("java.lang.String")))
int1 = StringUtils.length("java.version")
string2 = StringUtils.substringBeforeLast("TJ", JObject(None, JClass("java.lang.String")))
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = "TJ"
stringArray0[1] = "TJ"
stringArray0[2] = "TJ"
stringArray0[3] = None
stringArray0[4] = "bV])OZl';$2$l.}!"
stringArray0[5] = "bV])OZl';$2$l.}!"
stringArray0[6] = "TJ"
stringArray0[7] = None
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "bV])OZl';$2$l.}!", stringArray0, stringArray0)
__record_result__('test12', 'FAILING', result)

# Test 5390
# --- translated method: test5390 ---
stringArray0 = JArray(JClass("java.lang.String"))(13)
stringArray0[1] = "SecurityException occurred during 1.6 backcompat code"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "SecurityException occurred during 1.6 backcompat code", stringArray0, stringArray0)
__record_result__('test5390', 'FAILING', result)

# Test 5881
# --- translated method: test5881 ---
string0 = StringUtils.stripToEmpty("lzMFnC?P")
stringArray0 = JArray(JClass("java.lang.String"))(4)
stringArray0[0] = "lzMFnC?P"
stringArray0[1] = "lzMFnC?P"
stringArray0[2] = "lzMFnC?P"
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "lzMFnC?P", stringArray0, stringArray0)
__record_result__('test5881', 'FAILING', result)


# Test 18
# --- translated method: test18 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test18', 'FAILING', result)

# Test 18
# --- translated method: test18_dup5 ---
string0 = StringUtils.replaceOnce("`=_r+'=X#", "jhTj49", "`=_r+'=X#")
stringArray0 = JArray(JClass("java.lang.String"))(3)
stringArray0[0] = "jhTj49"
stringArray0[1] = "jhTj49"
string1 = StringUtils.defaultString("jhTj49", "L5SGq0z#\"m")
string2 = StringUtils.replaceEachRepeatedly("_pjlmcxgqqxpi'p_e&     *orlvi!                           ", stringArray0, stringArray0)
int0 = StringUtils.countMatches("`=_r+'=X#", "lFr5xt0:+K@L")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_replaceEach(StringUtils, "jhTj49", stringArray0, stringArray0)
__record_result__('test18', 'FAILING', result)
