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

__record_result__('testunknown', 'FAILING', '__no_mut_call_found__')

# Test 4648
# --- translated method: test4648 ---
strBuilder0 = StrBuilder("-!RdDM ~/pd}<")
string0 = strBuilder0.leftString(5)
strBuilder1 = strBuilder0.replaceAll("-!RdD", "-!RdDM ~/pd}<")
strBuilder2 = strBuilder1.append("-!RdD")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_deleteAll(strBuilder2, "-!RdDM ~/pd}<")
__record_result__('test4648', 'FAILING', result)

# Test 4357
# --- translated method: test4357 ---
strBuilder1 = strBuilder0.insert(0, JObject("(Fs", JClass("java.lang.Object")))
StrBuilderClass = JClass("org.apache.commons.lang.text.StrBuilder")
sizeField = StrBuilderClass.class_.getDeclaredField("size")
sizeField.setAccessible(True)
sizeField.setInt(strBuilder1, 4)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_deleteAll(strBuilder1, "(Fs")
__record_result__('test4357', 'FAILING', result)

# Test 9095
# --- translated method: test9095 ---
strBuilder0 = StrBuilder("defects4j.instrumentation.enabled")
strMatcher0 = StrMatcher.quoteMatcher()
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
strBuilder_StrBuilderReader0 = strBuilder0.asReader()
int0 = strBuilder0.lastIndexOf(strMatcher0)
strBuilder_StrBuilderReader0.reset()
StrBuilderClass = JClass("org.apache.commons.lang.text.StrBuilder")
sizeField = StrBuilderClass.class_.getDeclaredField("size")
sizeField.setAccessible(True)
sizeField.setInt(strBuilder0, 361)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_deleteAll(strBuilder0, "defects4j.instrumentation.enabled")
__record_result__('test9095', 'FAILING', result)

# Test 10561
# --- translated method: test10561 ---
strBuilder0 = StrBuilder("defects4j.instrumentation.enabled")
strMatcher0 = StrMatcher.quoteMatcher()
strBuilder1 = strBuilder0.deleteFirst("t&{")
strBuilder2 = strBuilder1.append(JFloat(1.0))
string0 = strBuilder1.midString((-1783), 43)
StrBuilderClass = JClass("org.apache.commons.lang.text.StrBuilder")
sizeField = StrBuilderClass.class_.getDeclaredField("size")
sizeField.setAccessible(True)
sizeField.setInt(strBuilder1, 361)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_deleteAll(strBuilder1, "defects4j.instrumentation.enabled")
__record_result__('test10561', 'FAILING', result)

# Test 2107
# --- translated method: test2107 ---
strBuilder0 = StrBuilder("defects4j.instrumentation.enabled")
strMatcher0 = StrMatcher.quoteMatcher()
strTokenizer0 = strBuilder0.asTokenizer()
strBuilder_StrBuilderReader0 = strBuilder0.asReader()
strBuilder_StrBuilderReader0.reset()
StrBuilderClass = JClass("org.apache.commons.lang.text.StrBuilder")
sizeField = StrBuilderClass.class_.getDeclaredField("size")
sizeField.setAccessible(True)
sizeField.setInt(strBuilder0, 361)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_deleteAll(strBuilder0, "defects4j.instrumentation.enabled")
__record_result__('test2107', 'FAILING', result)

# Test 6677
# --- translated method: test6677 ---
strBuilder0 = StrBuilder("awt.toolkit")
strBuilder1 = strBuilder0.append("Ey")
strBuilder2 = strBuilder1.setNewLineText("awt.toolkit")
strBuilder3 = strBuilder0.deleteFirst("Ey")
strMatcher0 = StrMatcher.charMatcher('k')
strMatcher1 = StrMatcher.charMatcher('k')
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_deleteAll(strBuilder1, "Ey")
__record_result__('test6677', 'FAILING', result)

# Test 9925
# --- translated method: test9925 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.deleteFirst("")
int0 = strBuilder0.indexOf("")
strBuilder2 = strBuilder0.ensureCapacity(108)
strBuilder3 = strBuilder1.append(False)
strBuilder4 = strBuilder2.append("'\"")
strMatcher_TrimMatcher0 = StrMatcher.trimMatcher()
strBuilder5 = strBuilder1.deleteFirst("'\"")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_deleteAll(strBuilder2, "'\"")
__record_result__('test9925', 'FAILING', result)

# Test 10172
# --- translated method: test10172 ---
strBuilder0 = StrBuilder("end < start")
strMatcher0 = StrMatcher.trimMatcher()
int0 = strBuilder0.lastIndexOf(strMatcher0)
strMatcher1 = StrMatcher.stringMatcher(JObject(None, JClass("java.lang.String")))
strBuilder1 = strBuilder0.replaceFirst(strMatcher0, "end < start")
StrBuilderClass = JClass("org.apache.commons.lang.text.StrBuilder")
sizeField = StrBuilderClass.class_.getDeclaredField("size")
sizeField.setAccessible(True)
sizeField.setInt(strBuilder0, 845)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_deleteAll(strBuilder0, "end < start")
__record_result__('test10172', 'FAILING', result)

# Test 10971
# --- translated method: test10971 ---
strBuilder0 = StrBuilder("end < start")
stringBuffer0 = StringBuffer("end < start")
writer0 = strBuilder0.asWriter()
strBuilder1 = strBuilder0.append(stringBuffer0)
StrBuilderClass = JClass("org.apache.commons.lang.text.StrBuilder")
sizeField = StrBuilderClass.class_.getDeclaredField("size")
sizeField.setAccessible(True)
sizeField.setInt(strBuilder0, 845)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_deleteAll(strBuilder0, "end < start")
__record_result__('test10971', 'FAILING', result)

# Test 10736
# --- translated method: test10736 ---
strBuilder0 = StrBuilder("end < start")
StrBuilderClass = JClass("org.apache.commons.lang.text.StrBuilder")
sizeField = StrBuilderClass.class_.getDeclaredField("size")
sizeField.setAccessible(True)
sizeField.setInt(strBuilder0, 845)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_deleteAll(strBuilder0, "end < start")
__record_result__('test10736', 'FAILING', result)

# Test 7956
# --- translated method: test7956 ---
strBuilder0 = StrBuilder("defects4j.instrumentation.enabled")
strMatcher0 = StrMatcher.quoteMatcher()
strBuilder_StrBuilderTokenizer0 = strBuilder0.asTokenizer()
StrBuilderClass = JClass("org.apache.commons.lang.text.StrBuilder")
sizeField = StrBuilderClass.class_.getDeclaredField("size")
sizeField.setAccessible(True)
sizeField.setInt(strBuilder0, 361)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_deleteAll(strBuilder0, "defects4j.instrumentation.enabled")
__record_result__('test7956', 'FAILING', result)

# Test 1209
# --- translated method: test1209 ---
strBuilder0 = StrBuilder("defects4j.instrumentation.enabled")
strMatcher0 = StrMatcher.quoteMatcher()
strTokenizer0 = strBuilder0.asTokenizer()
strBuilder_StrBuilderReader0 = strBuilder0.asReader()
strBuilder_StrBuilderReader0.reset()
StrBuilderClass = JClass("org.apache.commons.lang.text.StrBuilder")
sizeField = StrBuilderClass.class_.getDeclaredField("size")
sizeField.setAccessible(True)
sizeField.setInt(strBuilder0, 361)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_deleteAll(strBuilder0, "defects4j.instrumentation.enabled")
__record_result__('test1209', 'FAILING', result)
