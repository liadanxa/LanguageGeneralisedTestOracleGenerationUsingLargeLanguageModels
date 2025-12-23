import os, glob, jpype, jpype.imports

# --------- JVM + CLASSPATH SETUP ----------
BUNDLE = (r"Defects4J\Math-95b-bundle")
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

# Source: D:\Masterthesis\evorepair_extracted_tests_out1\Math_95\PassingTests.java

from java.io import File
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
from java.util import Date
from java.util import GregorianCalendar
from java.util import HashMap
from java.util import HashSet
from java.util import LinkedList
from java.util import List
from java.util import Map
from java.util import Random
from java.util import Set
from java.util import SimpleTimeZone
from java.util import Stack
from java.util import TimeZone
from org.apache.commons.math.distribution import FDistributionImpl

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

__record_result__('testunknown', 'PASSING', '__no_mut_call_found__')
# Test 62609
# --- translated method: test62609 ---
fDistributionImpl0 = FDistributionImpl(1.26967451324401, Double.NaN)
double0 = fDistributionImpl0.cumulativeProbability(1.26967451324401)
double1 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.26967451324401)
double2 = fDistributionImpl0.cumulativeProbability(Double.NaN)
result = oracle_getInitialDomain(fDistributionImpl0, Double.NaN)
__record_result__('test62609', 'PASSING', result)

# Test 66
# --- translated method: test66 ---
double0 = 257.0969
fDistributionImpl0 = FDistributionImpl(257.0969, 257.0969)
double1 = fDistributionImpl0.cumulativeProbability(385.67256, 385.67256)
result = oracle_getInitialDomain(fDistributionImpl0, (-0.4919138160976202))
__record_result__('test66', 'PASSING', result)

# Test 1091
# --- translated method: test1091 ---
double0 = 4391.9311519214
fDistributionImpl0 = FDistributionImpl(4391.9311519214, 4391.9311519214)
double1 = fDistributionImpl0.cumulativeProbability(4391.9311519214)
double2 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308)
fDistributionImpl0.setNumeratorDegreesOfFreedom(4391.9311519214)
double3 = fDistributionImpl0.cumulativeProbability(Double.NaN, 1.7976931348623157E308)
fDistributionImpl0.setDenominatorDegreesOfFreedom(1869.167493609667)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double4 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double5 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 377.148838)
result = oracle_getInitialDomain(fDistributionImpl0, (-83.51715065813107))
__record_result__('test1091', 'PASSING', result)

# Test 76
# --- translated method: test76 ---
fDistributionImpl0 = FDistributionImpl(358.793179103, 358.793179103)
fDistributionImpl0.setDenominatorDegreesOfFreedom(358.793179103)
fDistributionImpl0.setNumeratorDegreesOfFreedom(865.912)
result = oracle_getInitialDomain(fDistributionImpl0, 865.912)
__record_result__('test76', 'PASSING', result)

# Test 12
# --- translated method: test12 ---
fDistributionImpl0 = FDistributionImpl(14.136097974741746, 14.136097974741746)
double0 = fDistributionImpl0.cumulativeProbability(14.136097974741746, 14.136097974741746)
double1 = fDistributionImpl0.cumulativeProbability(14.136097974741746)
fDistributionImpl0.setDenominatorDegreesOfFreedom(14.136097974741746)
double2 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double3 = 4.652362892704858E-5
double4 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", (-4334.71656823))
double5 = fDistributionImpl0.cumulativeProbability(4.652362892704858E-5)
double6 = fDistributionImpl0.cumulativeProbability(0.9999940249350625)
fDistributionImpl0.setNumeratorDegreesOfFreedom(0.4999955973461078)
double7 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
double8 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getDomainUpperBound", 0.4999955973461078)
result = oracle_getInitialDomain(fDistributionImpl0, (-47.96091))
__record_result__('test12', 'PASSING', result)

# Test 6
# --- translated method: test6 ---
double0 = 4391.9311519214
fDistributionImpl0 = FDistributionImpl(4391.9311519214, 4391.9311519214)
double1 = fDistributionImpl0.cumulativeProbability((-3187.3280221))
double2 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308)
fDistributionImpl0.setNumeratorDegreesOfFreedom(4391.9311519214)
double3 = fDistributionImpl0.cumulativeProbability(Double.NaN, 1.7976931348623157E308)
fDistributionImpl0.setDenominatorDegreesOfFreedom(1869.167493609667)
double4 = 483.59644
fDistributionImpl0.setDenominatorDegreesOfFreedom(483.59644)
double5 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 377.148838)
result = oracle_getInitialDomain(fDistributionImpl0, (-83.51715065813107))
__record_result__('test6', 'PASSING', result)

# Test 61703
# --- translated method: test61703 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.cumulativeProbability(0.0)
double1 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 0.0)
double2 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 0.0)
double3 = fDistributionImpl0.cumulativeProbability(2192.5687742172618)
double4 = fDistributionImpl0.cumulativeProbability(437.4502497681614)
result = oracle_getInitialDomain(fDistributionImpl0, (-247.58412486))
__record_result__('test61703', 'PASSING', result)

# Test 6916
# --- translated method: test6916 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.cumulativeProbability(0.0)
double1 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 0.0)
double2 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 0.0)
double3 = fDistributionImpl0.cumulativeProbability(2192.5687742172618)
result = oracle_getInitialDomain(fDistributionImpl0, (-247.58412486))
__record_result__('test6916', 'PASSING', result)

# Test 33
# --- translated method: test33 ---
double0 = 4882.751022463
fDistributionImpl0 = FDistributionImpl(4882.751022463, 1951.691)
double1 = fDistributionImpl0.cumulativeProbability(1951.691, 2225.0)
double2 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
result = oracle_getInitialDomain(fDistributionImpl0, 4882.751022463)
__record_result__('test33', 'PASSING', result)

# Test 5
# --- translated method: test5 ---
fDistributionImpl0 = FDistributionImpl(2211.3091218, 743.8895887977)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2211.3091218)
result = oracle_getInitialDomain(fDistributionImpl0, (-2842.5874795))
__record_result__('test5', 'PASSING', result)

# Test 3
# --- translated method: test3 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
result = oracle_getInitialDomain(fDistributionImpl0, (-688.098326))
__record_result__('test3', 'PASSING', result)

# Test 2420
# --- translated method: test2420 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.cumulativeProbability((-1.0))
double1 = fDistributionImpl0.cumulativeProbability(0.0)
double2 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", (-688.098326))
double3 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double4 = fDistributionImpl0.cumulativeProbability(Double.NaN)
double5 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
result = oracle_getInitialDomain(fDistributionImpl0, 0.0)
__record_result__('test2420', 'PASSING', result)

# Test 1633
# --- translated method: test1633 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.cumulativeProbability((-1.0))
double1 = fDistributionImpl0.cumulativeProbability(0.0)
result = oracle_getInitialDomain(fDistributionImpl0, (-688.098326))
__record_result__('test1633', 'PASSING', result)

# Test 89
# --- translated method: test89 ---
fDistributionImpl0 = FDistributionImpl(4105.6442002161, 4105.6442002161)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 4105.6442002161)
result = oracle_getInitialDomain(fDistributionImpl0, 4105.6442002161)
__record_result__('test89', 'PASSING', result)

# Test 55
# --- translated method: test55 ---
fDistributionImpl0 = FDistributionImpl(0.5, 2730.280822035225)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2158.30171983878)
fDistributionImpl0.setNumeratorDegreesOfFreedom(2730.280822035225)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2730.280822035225)
double0 = fDistributionImpl0.cumulativeProbability(288.7446, 2158.30171983878)
fDistributionImpl0.setDenominatorDegreesOfFreedom(2371.31718563)
result = oracle_getInitialDomain(fDistributionImpl0, (-224.7857))
__record_result__('test55', 'PASSING', result)

# Test 45
# --- translated method: test45 ---
double0 = 907.31847518
fDistributionImpl0 = FDistributionImpl(6903.92438, 907.31847518)
double1 = fDistributionImpl0.cumulativeProbability(907.31847518)
double2 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 0.0)
double3 = fDistributionImpl0.inverseCumulativeProbability(0.0)
result = oracle_getInitialDomain(fDistributionImpl0, 0.0)
__record_result__('test45', 'PASSING', result)

# Test 37
# --- translated method: test37 ---
fDistributionImpl0 = FDistributionImpl(3992.14627246, 3992.14627246)
result = oracle_getInitialDomain(fDistributionImpl0, (-188.13838))
__record_result__('test37', 'PASSING', result)

# Test 3
# --- translated method: test3_dup1 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
result = oracle_getInitialDomain(fDistributionImpl0, (-688.098326))
__record_result__('test3', 'PASSING', result)

# Test 2025
# --- translated method: test2025 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = 1719.1138
fDistributionImpl0.setDenominatorDegreesOfFreedom(1719.1138)
double2 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
double3 = fDistributionImpl0.cumulativeProbability((-59.59796035547549))
fDistributionImpl0.setDenominatorDegreesOfFreedom(1719.1138)
double4 = 2017.7054612
double5 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getDomainUpperBound", (-1954.7998020664832))
double6 = 0.0
result = oracle_getInitialDomain(fDistributionImpl0, 1976.84907245)
__record_result__('test2025', 'PASSING', result)

# Test 31
# --- translated method: test31 ---
fDistributionImpl0 = FDistributionImpl(1269.4794208, 1269.4794208)
double0 = (-1257.6524207445873)
double1 = fDistributionImpl0.cumulativeProbability((-1257.6524207445873))
double2 = 0.0
double3 = fDistributionImpl0.cumulativeProbability(0.0)
double4 = fDistributionImpl0.cumulativeProbability((-1154.0))
double5 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", (-1257.6524207445873))
double6 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 0.0)
double7 = fDistributionImpl0.cumulativeProbability(0.0)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1269.4794208)
result = oracle_getInitialDomain(fDistributionImpl0, 1269.4794208)
__record_result__('test31', 'PASSING', result)

# Test 3
# --- translated method: test3_dup2 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
result = oracle_getInitialDomain(fDistributionImpl0, (-688.098326))
__record_result__('test3', 'PASSING', result)

# Test 2643
# --- translated method: test2643 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
result = oracle_getInitialDomain(fDistributionImpl0, 867.825)
__record_result__('test2643', 'PASSING', result)

# Test 1502
# --- translated method: test1502 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
double3 = fDistributionImpl0.inverseCumulativeProbability(0.0)
result = oracle_getInitialDomain(fDistributionImpl0, Double.NaN)
__record_result__('test1502', 'PASSING', result)

# Test 1421
# --- translated method: test1421 ---
fDistributionImpl0 = FDistributionImpl(1644.225441943277, 1644.225441943277)
result = oracle_getInitialDomain(fDistributionImpl0, 1644.225441943277)
__record_result__('test1421', 'PASSING', result)

# Test 1293
# --- translated method: test1293 ---
fDistributionImpl0 = FDistributionImpl(1644.225441943277, 1644.225441943277)
result = oracle_getInitialDomain(fDistributionImpl0, 1644.225441943277)
__record_result__('test1293', 'PASSING', result)

# Test 955
# --- translated method: test955 ---
fDistributionImpl0 = FDistributionImpl(1644.225441943277, 1644.225441943277)
result = oracle_getInitialDomain(fDistributionImpl0, 1644.225441943277)
__record_result__('test955', 'PASSING', result)

# Test 5
# --- translated method: test5_dup1 ---
double0 = 158.9
fDistributionImpl0 = FDistributionImpl(158.9, 158.9)
result = oracle_getInitialDomain(fDistributionImpl0, 158.9)
__record_result__('test5', 'PASSING', result)

# Test 3
# --- translated method: test3_dup3 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
result = oracle_getInitialDomain(fDistributionImpl0, (-688.098326))
__record_result__('test3', 'PASSING', result)

# Test 3068
# --- translated method: test3068 ---
fDistributionImpl0 = FDistributionImpl(4781.29734021, 4781.29734021)
double0 = fDistributionImpl0.cumulativeProbability(4781.29734021, 4781.29734021)
result = oracle_getInitialDomain(fDistributionImpl0, 1.999088349706718)
__record_result__('test3068', 'PASSING', result)

# Test 2593
# --- translated method: test2593 ---
double0 = 383.190686
fDistributionImpl0 = FDistributionImpl(383.190686, 57.15623566586292)
result = oracle_getInitialDomain(fDistributionImpl0, 57.15623566586292)
__record_result__('test2593', 'PASSING', result)

# Test 2080
# --- translated method: test2080 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
result = oracle_getInitialDomain(fDistributionImpl0, 1.7976931348623157E308)
__record_result__('test2080', 'PASSING', result)

# Test 11
# --- translated method: test11 ---
double0 = 1031.1979554968502
fDistributionImpl0 = FDistributionImpl(1031.1979554968502, 1031.1979554968502)
result = oracle_getInitialDomain(fDistributionImpl0, 1031.1979554968502)
__record_result__('test11', 'PASSING', result)

# Test 3
# --- translated method: test3_dup4 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
result = oracle_getInitialDomain(fDistributionImpl0, (-688.098326))
__record_result__('test3', 'PASSING', result)

# Test 2344
# --- translated method: test2344 ---
fDistributionImpl0 = FDistributionImpl(527.67085, 14.136097974741746)
result = oracle_getInitialDomain(fDistributionImpl0, 14.136097974741746)
__record_result__('test2344', 'PASSING', result)

# Test 89
# --- translated method: test89_dup1 ---
double0 = 1371.94586296872
fDistributionImpl0 = FDistributionImpl(1371.94586296872, 1371.94586296872)
double1 = 1012.0
double2 = fDistributionImpl0.cumulativeProbability(1012.0)
double3 = fDistributionImpl0.cumulativeProbability(0.0, 0.0)
result = oracle_getInitialDomain(fDistributionImpl0, (-417.56613))
__record_result__('test89', 'PASSING', result)

# Test 13
# --- translated method: test13_dup1 ---
double0 = 2302.7566775839
fDistributionImpl0 = FDistributionImpl(2302.7566775839, 2302.7566775839)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1617.3)
double1 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
result = oracle_getInitialDomain(fDistributionImpl0, 2302.7566775839)
__record_result__('test13', 'PASSING', result)

# Test 3
# --- translated method: test3_dup5 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
result = oracle_getInitialDomain(fDistributionImpl0, (-688.098326))
__record_result__('test3', 'PASSING', result)

# Test 3
# --- translated method: test3_dup6 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
result = oracle_getInitialDomain(fDistributionImpl0, (-688.098326))
__record_result__('test3', 'PASSING', result)

# Test 104784
# --- translated method: test104784 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
result = oracle_getInitialDomain(fDistributionImpl0, 1.7976931348623157E308)
__record_result__('test104784', 'PASSING', result)

# Test 104740
# --- translated method: test104740 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
result = oracle_getInitialDomain(fDistributionImpl0, 1.7976931348623157E308)
__record_result__('test104740', 'PASSING', result)

# Test 7341
# --- translated method: test7341 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
result = oracle_getInitialDomain(fDistributionImpl0, 1.7976931348623157E308)
__record_result__('test7341', 'PASSING', result)

# Test 11207
# --- translated method: test11207 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
result = oracle_getInitialDomain(fDistributionImpl0, 1.7976931348623157E308)
__record_result__('test11207', 'PASSING', result)

# Test 1663
# --- translated method: test1663 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
double2 = fDistributionImpl0.cumulativeProbability((-1.0))
double3 = fDistributionImpl0.cumulativeProbability(0.0)
double4 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double5 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 0.0)
double6 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", (-688.098326))
double7 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", Double.NaN)
result = oracle_getInitialDomain(fDistributionImpl0, 0.0)
__record_result__('test1663', 'PASSING', result)

# Test 97
# --- translated method: test97 ---
double0 = 223.76400881051
fDistributionImpl0 = FDistributionImpl(223.76400881051, 743.19369)
double1 = fDistributionImpl0.cumulativeProbability(743.19369)
result = oracle_getInitialDomain(fDistributionImpl0, 743.19369)
__record_result__('test97', 'PASSING', result)

# Test 35
# --- translated method: test35 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, 1560.83966444)
fDistributionImpl0.setNumeratorDegreesOfFreedom(Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.cumulativeProbability((-5607.2747374191), (-703.45070514867))
result = oracle_getInitialDomain(fDistributionImpl0, (-5607.2747374191))
__record_result__('test35', 'PASSING', result)

# Test 25
# --- translated method: test25 ---
double0 = 3378.6768
fDistributionImpl0 = FDistributionImpl(3378.6768, 2036.1566)
double1 = 0.0
result = oracle_getInitialDomain(fDistributionImpl0, 0.0)
__record_result__('test25', 'PASSING', result)

# Test 3
# --- translated method: test3_dup7 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
result = oracle_getInitialDomain(fDistributionImpl0, (-688.098326))
__record_result__('test3', 'PASSING', result)

# Test 2293
# --- translated method: test2293 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
double3 = (-688.098326)
result = oracle_getInitialDomain(fDistributionImpl0, (-688.098326))
__record_result__('test2293', 'PASSING', result)

# Test 2
# --- translated method: test2 ---
double0 = 648.0055763
fDistributionImpl0 = FDistributionImpl(648.0055763, 648.0055763)
result = oracle_getInitialDomain(fDistributionImpl0, 648.0055763)
__record_result__('test2', 'PASSING', result)

# Test 163030
# --- translated method: test163030 ---
fDistributionImpl0 = FDistributionImpl(1.0E-14, 57.15623566586292)
double0 = fDistributionImpl0.cumulativeProbability(3133.094500091)
double1 = fDistributionImpl0.cumulativeProbability(1.000000000000005)
fDistributionImpl0.setDenominatorDegreesOfFreedom(Double.POSITIVE_INFINITY)
double2 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 742.05792)
result = oracle_getInitialDomain(fDistributionImpl0, (-1800.9))
__record_result__('test163030', 'PASSING', result)

# Test 43
# --- translated method: test43 ---
double0 = 1753.0
fDistributionImpl0 = FDistributionImpl(1753.0, 1753.0)
result = oracle_getInitialDomain(fDistributionImpl0, 1753.0)
__record_result__('test43', 'PASSING', result)

# Test 3
# --- translated method: test3_dup8 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
result = oracle_getInitialDomain(fDistributionImpl0, (-688.098326))
__record_result__('test3', 'PASSING', result)

# Test 451
# --- translated method: test451 ---
double0 = 1344.485143
fDistributionImpl0 = FDistributionImpl(1344.485143, 1344.485143)
double1 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getDomainUpperBound", (-890.888370539))
double2 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", (-890.888370539))
double3 = 0.5
result = oracle_getInitialDomain(fDistributionImpl0, 0.5)
__record_result__('test451', 'PASSING', result)

# Test 37
# --- translated method: test37_dup1 ---
fDistributionImpl0 = FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = 60.92217055
double2 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 60.92217055)
double3 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
fDistributionImpl0.setDenominatorDegreesOfFreedom(60.92217055)
fDistributionImpl0.setDenominatorDegreesOfFreedom(60.92217055)
double4 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 60.92217055)
result = oracle_getInitialDomain(fDistributionImpl0, 1.0339430808697525)
__record_result__('test37', 'PASSING', result)

# Test 17
# --- translated method: test17_dup1 ---
double0 = 2473.01032782
fDistributionImpl0 = FDistributionImpl(2473.01032782, 2.1743961811521265E-4)
double1 = 5473.03
fDistributionImpl0.setNumeratorDegreesOfFreedom(5473.03)
fDistributionImpl0.setDenominatorDegreesOfFreedom(1082.1371301241384)
double2 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
double3 = (-1372.7347939339138)
double4 = fDistributionImpl0.cumulativeProbability((-1372.7347939339138))
double5 = 643.0
double6 = fDistributionImpl0.cumulativeProbability((-5326.120786490073))
double7 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 0.0)
double8 = (-9.837447530487956E-5)
double9 = fDistributionImpl0.cumulativeProbability((-9.837447530487956E-5))
double10 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 2.1743961811521265E-4)
double11 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", (-1.0))
result = oracle_getInitialDomain(fDistributionImpl0, 1482.1502)
__record_result__('test17', 'PASSING', result)

# Test 3
# --- translated method: test3_dup9 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
result = oracle_getInitialDomain(fDistributionImpl0, (-688.098326))
__record_result__('test3', 'PASSING', result)

# Test 1754
# --- translated method: test1754 ---
double0 = 1.0
fDistributionImpl0 = FDistributionImpl(1.0, 1.0)
double1 = 1792.9304
fDistributionImpl0.setNumeratorDegreesOfFreedom(1792.9304)
fDistributionImpl0.setDenominatorDegreesOfFreedom(1792.9304)
double2 = fDistributionImpl0.inverseCumulativeProbability(1.0)
result = oracle_getInitialDomain(fDistributionImpl0, Double.POSITIVE_INFINITY)
__record_result__('test1754', 'PASSING', result)

# Test 886
# --- translated method: test886 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
result = oracle_getInitialDomain(fDistributionImpl0, 1.7976931348623157E308)
__record_result__('test886', 'PASSING', result)

# Test 37
# --- translated method: test37_dup2 ---
fDistributionImpl0 = FDistributionImpl(1295.66, 1295.66)
double0 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
result = oracle_getInitialDomain(fDistributionImpl0, 1295.66)
__record_result__('test37', 'PASSING', result)

# Test 3
# --- translated method: test3_dup10 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
result = oracle_getInitialDomain(fDistributionImpl0, (-688.098326))
__record_result__('test3', 'PASSING', result)

# Test 19
# --- translated method: test19 ---
fDistributionImpl0 = FDistributionImpl(1956.993583, 1956.993583)
result = oracle_getInitialDomain(fDistributionImpl0, 1956.993583)
__record_result__('test19', 'PASSING', result)

# Test 3
# --- translated method: test3_dup11 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
result = oracle_getInitialDomain(fDistributionImpl0, (-688.098326))
__record_result__('test3', 'PASSING', result)

# Test 4919
# --- translated method: test4919 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
result = oracle_getInitialDomain(fDistributionImpl0, 1.7976931348623157E308)
__record_result__('test4919', 'PASSING', result)

# Test 936
# --- translated method: test936 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
result = oracle_getInitialDomain(fDistributionImpl0, 1.7976931348623157E308)
__record_result__('test936', 'PASSING', result)

# Test 437
# --- translated method: test437 ---
double0 = 561.560399
fDistributionImpl0 = FDistributionImpl(561.560399, 561.560399)
double1 = 1.0E-15
double2 = 3463.442
double3 = 1.0E-8
double4 = fDistributionImpl0.cumulativeProbability(1.0E-8, 561.560399)
result = oracle_getInitialDomain(fDistributionImpl0, 3463.442)
__record_result__('test437', 'PASSING', result)

# Test 13
# --- translated method: test13_dup3 ---
double0 = 57.15623566586292
double1 = 812.6011965277986
fDistributionImpl0 = FDistributionImpl(57.15623566586292, 812.6011965277986)
double2 = Double.POSITIVE_INFINITY
result = oracle_getInitialDomain(fDistributionImpl0, Double.POSITIVE_INFINITY)
__record_result__('test13', 'PASSING', result)

# Test 3
# --- translated method: test3_dup12 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
result = oracle_getInitialDomain(fDistributionImpl0, (-688.098326))
__record_result__('test3', 'PASSING', result)

# Test 86228
# --- translated method: test86228 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", (-1.0))
double1 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", Double.POSITIVE_INFINITY)
double2 = fDistributionImpl0.cumulativeProbability((-3837.81207))
double3 = fDistributionImpl0.cumulativeProbability(447.1)
double4 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double5 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double6 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getDomainUpperBound", 1466.2483818)
double7 = fDistributionImpl0.cumulativeProbability((-48.060788743))
result = oracle_getInitialDomain(fDistributionImpl0, (-158.19))
__record_result__('test86228', 'PASSING', result)

# Test 86130
# --- translated method: test86130 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", (-1.0))
result = oracle_getInitialDomain(fDistributionImpl0, Double.POSITIVE_INFINITY)
__record_result__('test86130', 'PASSING', result)

# Test 85836
# --- translated method: test85836 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 2074.5208935)
result = oracle_getInitialDomain(fDistributionImpl0, Double.POSITIVE_INFINITY)
__record_result__('test85836', 'PASSING', result)

# Test 1478
# --- translated method: test1478 ---
double0 = Double.POSITIVE_INFINITY
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
result = oracle_getInitialDomain(fDistributionImpl0, Double.POSITIVE_INFINITY)
__record_result__('test1478', 'PASSING', result)

# Test 587
# --- translated method: test587 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
result = oracle_getInitialDomain(fDistributionImpl0, Double.POSITIVE_INFINITY)
__record_result__('test587', 'PASSING', result)

# Test 47
# --- translated method: test47 ---
double0 = 4183.4929675615
fDistributionImpl0 = FDistributionImpl(4183.4929675615, 4183.4929675615)
double1 = fDistributionImpl0.cumulativeProbability(0.0)
double2 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 4183.4929675615)
double3 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", (-1863.38301397))
fDistributionImpl0.setNumeratorDegreesOfFreedom(4183.4929675615)
double4 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
fDistributionImpl0.setNumeratorDegreesOfFreedom(4183.4929675615)
double5 = 0.0
double6 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double7 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 90.0)
result = oracle_getInitialDomain(fDistributionImpl0, 0.0)
__record_result__('test47', 'PASSING', result)

# Test 9
# --- translated method: test9 ---
double0 = 330.181656666
fDistributionImpl0 = FDistributionImpl(330.181656666, 330.181656666)
result = oracle_getInitialDomain(fDistributionImpl0, 1.0E-14)
__record_result__('test9', 'PASSING', result)

# Test 7
# --- translated method: test7_dup1 ---
double0 = 1014.06820820573
fDistributionImpl0 = FDistributionImpl(1014.06820820573, 1014.06820820573)
double1 = 0.0
double2 = fDistributionImpl0.cumulativeProbability(6.283185307179586)
double3 = fDistributionImpl0.cumulativeProbability(0.0)
result = oracle_getInitialDomain(fDistributionImpl0, 0.0)
__record_result__('test7', 'PASSING', result)

# Test 3
# --- translated method: test3_dup13 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
result = oracle_getInitialDomain(fDistributionImpl0, (-688.098326))
__record_result__('test3', 'PASSING', result)

# Test 2244
# --- translated method: test2244 ---
fDistributionImpl0 = FDistributionImpl(98.0387, 98.0387)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", (-3553.726059951622))
double1 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", (-60.085493396))
result = oracle_getInitialDomain(fDistributionImpl0, 98.0387)
__record_result__('test2244', 'PASSING', result)

# Test 756
# --- translated method: test756 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
result = oracle_getInitialDomain(fDistributionImpl0, 1.7976931348623157E308)
__record_result__('test756', 'PASSING', result)

# Test 456
# --- translated method: test456 ---
fDistributionImpl0 = FDistributionImpl(98.0387, 98.0387)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", (-3553.726059951622))
double1 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", (-60.085493396))
double2 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 98.0387)
fDistributionImpl0.setDenominatorDegreesOfFreedom(98.0387)
double3 = fDistributionImpl0.inverseCumulativeProbability(0.5)
fDistributionImpl0.setNumeratorDegreesOfFreedom(98.0387)
double4 = fDistributionImpl0.cumulativeProbability(1.0208249382800891, 1.0208249382800891)
double5 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 98.0387)
double6 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.0208249382800891)
double7 = fDistributionImpl0.cumulativeProbability(1.000894508572115, 1546.0)
fDistributionImpl0.setNumeratorDegreesOfFreedom(0.49823859053640607)
result = oracle_getInitialDomain(fDistributionImpl0, (-275.0))
__record_result__('test456', 'PASSING', result)

# Test 241
# --- translated method: test241 ---
fDistributionImpl0 = FDistributionImpl(3567.070228, 3567.070228)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.0208249382800891)
result = oracle_getInitialDomain(fDistributionImpl0, 1.0)
__record_result__('test241', 'PASSING', result)

# Test 19
# --- translated method: test19_dup1 ---
double0 = 2726.79063
fDistributionImpl0 = FDistributionImpl(2726.79063, 2726.79063)
double1 = (-3109.72532003436)
result = oracle_getInitialDomain(fDistributionImpl0, 0.5)
__record_result__('test19', 'PASSING', result)

# Test 3
# --- translated method: test3_dup14 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 1.7976931348623157E308)
double1 = fDistributionImpl0.cumulativeProbability((-1.0))
double2 = fDistributionImpl0.cumulativeProbability(0.0)
result = oracle_getInitialDomain(fDistributionImpl0, (-688.098326))
__record_result__('test3', 'PASSING', result)

# Test 3413
# --- translated method: test3413 ---
fDistributionImpl0 = FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double0 = fDistributionImpl0.inverseCumulativeProbability(0.9999999999999971)
result = oracle_getInitialDomain(fDistributionImpl0, (-3788.030441864))
__record_result__('test3413', 'PASSING', result)

# Test 414
# --- translated method: test414 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = 0.0
double1 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double2 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getDomainLowerBound", 3.399464998481189E-5)
double3 = fDistributionImpl0.cumulativeProbability(3.399464998481189E-5)
double4 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double5 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 0.0)
result = oracle_getInitialDomain(fDistributionImpl0, 0.0)
__record_result__('test414', 'PASSING', result)

# Test 92
# --- translated method: test92 ---
fDistributionImpl0 = FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", (-3788.030441864))
double1 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308)
double2 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getDomainLowerBound", 0.0)
double3 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0)
double4 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double5 = fDistributionImpl0.cumulativeProbability(0.0)
double6 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getDomainUpperBound", 1.7976931348623157E308)
double7 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double8 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
fDistributionImpl0.setNumeratorDegreesOfFreedom(Double.NaN)
result = oracle_getInitialDomain(fDistributionImpl0, 1.0)
__record_result__('test92', 'PASSING', result)

# Test 18
# --- translated method: test18 ---
fDistributionImpl0 = FDistributionImpl(2675.88, 2675.88)
double0 = fDistributionImpl0.cumulativeProbability(2675.88)
result = oracle_getInitialDomain(fDistributionImpl0, (-2143.11600917))
__record_result__('test18', 'PASSING', result)

# Test 16
# --- translated method: test16 ---
fDistributionImpl0 = FDistributionImpl(38.1774941, 38.1774941)
double0 = fDistributionImpl0.inverseCumulativeProbability(1.0E-14)
double1 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double2 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
double3 = (-770.882471581826)
double4 = 0.0
result = oracle_getInitialDomain(fDistributionImpl0, 38.1774941)
__record_result__('test16', 'PASSING', result)

# Test 73206
# --- translated method: test73206 ---
double0 = 2.0199858666467225
fDistributionImpl0 = FDistributionImpl(2.0199858666467225, 2.0199858666467225)
double1 = 1620.7031795447378
result = oracle_getInitialDomain(fDistributionImpl0, 2.0199858666467225)
__record_result__('test73206', 'PASSING', result)

# Test 1395
# --- translated method: test1395 ---
fDistributionImpl0 = FDistributionImpl(2675.88, 2675.88)
double0 = fDistributionImpl0.cumulativeProbability(2675.88)
result = oracle_getInitialDomain(fDistributionImpl0, (-2143.11600917))
__record_result__('test1395', 'PASSING', result)

# Test 42
# --- translated method: test42_dup1 ---
fDistributionImpl0 = FDistributionImpl(2675.88, 2675.88)
double0 = fDistributionImpl0.cumulativeProbability(2675.88)
result = oracle_getInitialDomain(fDistributionImpl0, (-2143.11600917))
__record_result__('test42', 'PASSING', result)

# Test 36
# --- translated method: test36 ---
fDistributionImpl0 = FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", (-3788.030441864))
double1 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308)
double2 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getDomainLowerBound", 0.0)
double3 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0)
double4 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double5 = fDistributionImpl0.cumulativeProbability(0.0)
double6 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getDomainUpperBound", 1.7976931348623157E308)
double7 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double8 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
fDistributionImpl0.setNumeratorDegreesOfFreedom(Double.NaN)
result = oracle_getInitialDomain(fDistributionImpl0, 1.0)
__record_result__('test36', 'PASSING', result)

# Test 33
# --- translated method: test33_dup2 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double1 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getDomainLowerBound", 3.399464998481189E-5)
double2 = fDistributionImpl0.cumulativeProbability(3.399464998481189E-5)
double3 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double4 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 0.0)
result = oracle_getInitialDomain(fDistributionImpl0, 0.0)
__record_result__('test33', 'PASSING', result)

# Test 27
# --- translated method: test27_dup3 ---
fDistributionImpl0 = FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double0 = fDistributionImpl0.inverseCumulativeProbability(0.9999999999999971)
result = oracle_getInitialDomain(fDistributionImpl0, (-3788.030441864))
__record_result__('test27', 'PASSING', result)

# Test 74788
# --- translated method: test74788 ---
fDistributionImpl0 = FDistributionImpl(1668.367853, 212.5039494936544)
result = oracle_getInitialDomain(fDistributionImpl0, 1668.367853)
__record_result__('test74788', 'PASSING', result)

# Test 74645
# --- translated method: test74645 ---
fDistributionImpl0 = FDistributionImpl(2.0655652803390607, 2.0655652803390607)
double0 = fDistributionImpl0.cumulativeProbability(981.0)
double1 = fDistributionImpl0.cumulativeProbability(981.0)
result = oracle_getInitialDomain(fDistributionImpl0, (-2928.880380501803))
__record_result__('test74645', 'PASSING', result)

# Test 62
# --- translated method: test62_dup1 ---
double0 = 93.6964556054862
fDistributionImpl0 = FDistributionImpl(93.6964556054862, 93.6964556054862)
double1 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 93.6964556054862)
double2 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 0.0)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0218110938617386)
result = oracle_getInitialDomain(fDistributionImpl0, 0.0)
__record_result__('test62', 'PASSING', result)

# Test 42
# --- translated method: test42_dup2 ---
fDistributionImpl0 = FDistributionImpl(2675.88, 2675.88)
double0 = fDistributionImpl0.cumulativeProbability(2675.88)
result = oracle_getInitialDomain(fDistributionImpl0, (-2143.11600917))
__record_result__('test42', 'PASSING', result)

# Test 36
# --- translated method: test36_dup1 ---
fDistributionImpl0 = FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double0 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", (-3788.030441864))
double1 = fDistributionImpl0.cumulativeProbability(1.7976931348623157E308)
double2 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getDomainLowerBound", 0.0)
double3 = fDistributionImpl0.inverseCumulativeProbability(Double.NaN)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.0)
double4 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double5 = fDistributionImpl0.cumulativeProbability(0.0)
double6 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getDomainUpperBound", 1.7976931348623157E308)
double7 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double8 = fDistributionImpl0.getDenominatorDegreesOfFreedom()
fDistributionImpl0.setNumeratorDegreesOfFreedom(Double.NaN)
result = oracle_getInitialDomain(fDistributionImpl0, 1.0)
__record_result__('test36', 'PASSING', result)

# Test 33
# --- translated method: test33_dup3 ---
fDistributionImpl0 = FDistributionImpl(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistributionImpl0.inverseCumulativeProbability(0.0)
double1 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getDomainLowerBound", 3.399464998481189E-5)
double2 = fDistributionImpl0.cumulativeProbability(3.399464998481189E-5)
double3 = fDistributionImpl0.getNumeratorDegreesOfFreedom()
double4 = _call_protected_double_method_with_double_arg(fDistributionImpl0, "getInitialDomain", 0.0)
result = oracle_getInitialDomain(fDistributionImpl0, 0.0)
__record_result__('test33', 'PASSING', result)

# Test 27
# --- translated method: test27_dup4 ---
fDistributionImpl0 = FDistributionImpl(1.7976931348623157E308, 1.7976931348623157E308)
fDistributionImpl0.setNumeratorDegreesOfFreedom(1.7976931348623157E308)
double0 = fDistributionImpl0.inverseCumulativeProbability(0.9999999999999971)
result = oracle_getInitialDomain(fDistributionImpl0, (-3788.030441864))
__record_result__('test27', 'PASSING', result)
