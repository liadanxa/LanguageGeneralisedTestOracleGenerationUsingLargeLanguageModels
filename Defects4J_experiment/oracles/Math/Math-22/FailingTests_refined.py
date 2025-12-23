import os, glob, jpype, jpype.imports

# --------- JVM + CLASSPATH SETUP ----------
BUNDLE = r"Defects4J\Math-22b-bundle"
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
import jpype
from jpype.types import JDouble  # needed for primitive double overload


EPS = 1e-9  # default numeric tolerance (edit if needed)


# LLM-FILL: map exceptions that *indicate the bug* → short reason (others => UNDEFINED)
FAIL_EXCEPTIONS = {
    "java.lang.IllegalArgumentException": "thrown for invalid input values (e.g., negative x)",
}


# LLM-FILL (ONE line): actually call the Java method-under-test (MuT).
# Keep exactly one of the example styles, then delete the rest/comment.
def CALL_MUT(receiver_or_class, *args, **kwargs):
    # --- EXAMPLE A (instance, primitive double overload) ---
    return receiver_or_class.density(JDouble(args[0]))


def oracle_density(receiver_or_class, *args, **kwargs):
    '''
    Return (verdict, message, details) where verdict ∈ {"PASSING","FAILING","UNDEFINED"}.
    Keep this signature and the overall structure unchanged.
    '''


    # (optional) LLM-FILL: tiny pre-state reads used by your rules (sizes, flags, fields)
    # size_before = receiver_or_class.size()  # example


    try:
        ret = CALL_MUT(receiver_or_class, *args, **kwargs)


    except jpype.JException as e:
        et = e.getClass().getName()  # JPype: Java exception class
        msg = str(e)


        # LLM-FILL (optional): gate by arg predicate if the bug only fails for specific inputs
        # if et == "java.lang.IllegalArgumentException" and args[0] < 0:
        #     return "FAILING", "negative input value for density", {"exception": et, "args": args}


        if et in FAIL_EXCEPTIONS:
            return "FAILING", f"{et}: {FAIL_EXCEPTIONS[et]}", {"exception": et, "args": args}
        return "UNDEFINED", f"{et}: {msg}", {"exception": et, "args": args}


    # (optional) LLM-FILL: tiny post-state reads for side-effect rules
    # size_after = receiver_or_class.size()


    # ----------------- LLM-FILL: FAILING rules (no-exception path) -----------------
    # Check if the returned value is NaN or infinite for valid inputs
    if ret != ret or ret == float('inf') or ret == float('-inf'):
        return "FAILING", "density returned NaN or infinite value", {"ret": str(ret), "args": args}


    # ----------------- (optional) LLM-FILL: PASS checks -----------------
    # If you need explicit confirmations (else default PASSING), require them here:
    # No additional pass checks needed; valid outputs are already checked.


    # Default: behaved as expected
    return "PASSING", "OK", {"ret": str(ret), "args": args}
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

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_22\FailingTests.java

# from java.io import File
# from java.lang import Boolean
# from java.lang import Byte
# from java.lang import Character
# from java.lang import Comparable
# from java.lang import Double
# from java.lang import Float
# from java.lang import Integer
# from java.lang import Long
# from java.lang import Math
# from java.lang import Number
# from java.lang import Object
# from java.lang import Short
# from java.lang import String
# from java.lang import System
# from java.net import URL
# from java.text import DateFormat
# from java.text import SimpleDateFormat
# from java.time import Clock
# from java.time import Instant
# from java.time import LocalDate
# from java.time import ZoneId
# from java.time import ZonedDateTime
# from java.time.chrono import HijrahDate
# from java.time.chrono import MinguoDate
# from java.util import ArrayList
# from java.util import Calendar
# from java.util import Collection
# from java.util import Collections
# from java.util import Date
# from java.util import GregorianCalendar
# from java.util import HashMap
# from java.util import HashSet
# from java.util import LinkedList
# from java.util import List
# from java.util import Map
# from java.util import Random
# from java.util import Set
# from java.util import SimpleTimeZone
# from java.util import Stack
# from java.util import TimeZone
# from java.util.stream import DoubleStream
# from java.util.stream import LongStream
from org.apache.commons.math3.distribution import AbstractRealDistribution
from org.apache.commons.math3.distribution import FDistribution
from org.apache.commons.math3.random import ISAACRandom
# from org.apache.commons.math3.random import JDKRandomGenerator
# from org.apache.commons.math3.random import MersenneTwister
# from org.apache.commons.math3.random import RandomGenerator
from org.apache.commons.math3.random import Well1024a
from org.apache.commons.math3.random import Well19937a
from org.apache.commons.math3.random import Well19937c
from org.apache.commons.math3.random import Well44497a
from org.apache.commons.math3.random import Well44497b
from org.apache.commons.math3.random import Well512a
# from org.jfree.data.time import Day
# from org.jfree.data.time import FixedMillisecond
# from org.jfree.data.time import Hour
# from org.jfree.data.time import Millisecond
# from org.jfree.data.time import Minute
# from org.jfree.data.time import Month
# from org.jfree.data.time import Second
# from org.jfree.data.time import SerialDate
# from org.jfree.data.time import SimpleTimePeriod
# from org.jfree.data.time import SpreadsheetDate
# from org.jfree.data.time import TimeSeries
# from org.jfree.data.time import TimeSeriesDataItem
# from org.jfree.data.time import Week
# from org.jfree.data.time import Year
# from org.jfree.data.xy import CategoryTableXYDataset
# from org.jfree.data.xy import DefaultTableXYDataset
# from org.jfree.data.xy import DefaultXYDataset
# from org.jfree.data.xy import OHLCDataItem
# from org.jfree.data.xy import XYDataItem
# from org.jfree.data.xy import XYDatasetTableModel
# from org.jfree.data.xy import XYSeries
# from org.junit import After
# from org.junit import Before
# from org.junit import Test
# from org.junit.runner import RunWith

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

__record_result__('testunknown', 'FAILING', '__no_mut_call_found__')
# Test 1598
# --- translated method: test1598 ---
fDistribution0 = FDistribution(1894.7975995739062, 326.5817889)
double0 = fDistribution0.cumulativeProbability(6.652077344634508)
fDistribution0.reseedRandomGenerator((JLong(-3446)))
double1 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY
double2 = fDistribution0.density((-106.19685041163))
double3 = fDistribution0.getNumericalVariance()
double4 = fDistribution0.cumulativeProbability(1.0)
fDistribution0.reseedRandomGenerator((JLong(-37)))
well19937c0 = Well19937c()
fDistribution1 = FDistribution(well19937c0, 1667.8, 4096.0, 15302.330627222527)
double5 = fDistribution1.cumulativeProbability(1.0E-6)
double6 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY
#double7 = fDistribution1.getSolverAbsoluteAccuracy()
fDistribution2 = FDistribution(Double.NaN, 1894.7975995739062, 14.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution2, 0.0)
__record_result__('test1598', 'FAILING', result)

# Test 3069
# --- translated method: test3069 ---
fDistribution0 = FDistribution(1920.0, 2.800552834259E-8)
fDistribution0.reseedRandomGenerator(JLong(1059))
double0 = fDistribution0.sample()
double1 = fDistribution0.density(JLong(1059))
double2 = fDistribution0.sample()
fDistribution0.reseedRandomGenerator(JLong(4577762542105553359))
double3 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test3069', 'FAILING', result)

# Test 2839
# --- translated method: test2839 ---
fDistribution0 = FDistribution(1920.0, 2.800552834259E-8)
fDistribution0.reseedRandomGenerator(JLong(1059))
double0 = fDistribution0.sample()
double1 = fDistribution0.density(JLong(1059))
fDistribution0.reseedRandomGenerator(JLong(4577762542105553359))
double2 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY
fDistribution0.reseedRandomGenerator(JLong(1059))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test2839', 'FAILING', result)

# Test 985
# --- translated method: test985 ---
fDistribution0 = FDistribution(1920.0, 2.800552834259E-8)
fDistribution0.reseedRandomGenerator(JLong(1059))
double0 = fDistribution0.sample()
double1 = fDistribution0.density(JLong(1059))
fDistribution0.reseedRandomGenerator(JLong(4577762542105553359))
double2 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test985', 'FAILING', result)

# Test 48
# --- translated method: test48 ---
fDistribution0 = FDistribution(1205.812593154211, 1205.812593154211, 1205.812593154211)
double0 = fDistribution0.getNumericalVariance()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test48', 'FAILING', result)

# Test 60
# --- translated method: test60 ---
fDistribution0 = FDistribution(0.5, 0.5)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test60', 'FAILING', result)

# Test 1010
# --- translated method: test1010 ---
fDistribution0 = FDistribution(2.4129724502563477, 2.4129724502563477)
double0 = fDistribution0.density(2029.917524079224)
double1 = fDistribution0.cumulativeProbability(JDouble(1))
fDistribution0.reseedRandomGenerator((JLong(-3183605296591799669)))
fDistribution0.reseedRandomGenerator((JLong(-3183605296591799669)))
doubleArray0 = fDistribution0.sample(1)
double2 = fDistribution0.density(2.4129724502563477)
double3 = fDistribution0.density((-1229.46))
double4 = fDistribution0.cumulativeProbability(2.4129724502563477)
double5 = fDistribution0.density((JLong(-9223372036854775808)))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test1010', 'FAILING', result)

# Test 22
# --- translated method: test22 ---
fDistribution0 = FDistribution(7.515630833946181E-8, 7.515630833946181E-8, 1087.9496)
double0 = fDistribution0.sample()
double1 = fDistribution0.density(7.515630833946181E-8)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test22', 'FAILING', result)

# Test 3114
# --- translated method: test3114 ---
fDistribution0 = FDistribution(4.0, 4.0)
double0 = fDistribution0.sample()
double1 = fDistribution0.density(4.0)
double2 = fDistribution0.cumulativeProbability(4.0)
double3 = fDistribution0.getNumericalVariance()
double4 = fDistribution0.cumulativeProbability(Double.POSITIVE_INFINITY)
double5 = fDistribution0.getSupportLowerBound()
double6 = fDistribution0.getNumericalVariance()
fDistribution0.reseedRandomGenerator((JLong(-1961)))
double7 = fDistribution0.density(306.06)
double8 = fDistribution0.inverseCumulativeProbability(0.0)
double9 = fDistribution0.density(0.0)
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double10 = fDistribution0.sample()
double11 = fDistribution0.getDenominatorDegreesOfFreedom()
boolean1 = fDistribution0.isSupportConnected()
boolean2 = fDistribution0.isSupportUpperBoundInclusive()
double12 = fDistribution0.sample()
double13 = fDistribution0.getNumericalVariance()
double14 = fDistribution0.density(0.0)
double15 = fDistribution0.sample()
double16 = fDistribution0.cumulativeProbability(Double.NaN)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test3114', 'FAILING', result)

# Test 2280
# --- translated method: test2280 ---
fDistribution0 = FDistribution(1.7636451721191406, 1.7636451721191406, 1.7636451721191406)
double0 = fDistribution0.density(1.7636451721191406)
double1 = fDistribution0.density(1.7636451721191406)
double2 = fDistribution0.density(1.7636451721191406)
double3 = fDistribution0.sample()
double4 = fDistribution0.density(1.7636451721191406)
double5 = fDistribution0.getNumericalVariance()
double6 = fDistribution0.density(0.12225098013270431)
double7 = fDistribution0.density(Double.NaN)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test2280', 'FAILING', result)

# Test 2800
# --- translated method: test2800 ---
fDistribution0 = FDistribution(4.0, 4.0)
double0 = fDistribution0.sample()
double1 = fDistribution0.density(4.0)
double2 = fDistribution0.cumulativeProbability(4.0)
double3 = fDistribution0.getNumericalVariance()
double4 = fDistribution0.cumulativeProbability(Double.POSITIVE_INFINITY)
double5 = fDistribution0.getSupportLowerBound()
double6 = fDistribution0.getNumericalVariance()
fDistribution0.reseedRandomGenerator((JLong(-1961)))
double7 = fDistribution0.density(306.06)
double8 = fDistribution0.inverseCumulativeProbability(0.0)
double9 = fDistribution0.density(0.0)
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double10 = fDistribution0.sample()
double11 = fDistribution0.getDenominatorDegreesOfFreedom()
double12 = fDistribution0.density(584.0)
double13 = fDistribution0.density(Double.NaN)
#double14 = fDistribution0.getSolverAbsoluteAccuracy()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test2800', 'FAILING', result)

# Test 3341
# --- translated method: test3341 ---
fDistribution0 = FDistribution(1316.275325, 1.6960809230804443, (-1924.0))
fDistribution0.reseedRandomGenerator((JLong(-2454)))
double0 = fDistribution0.getNumericalVariance()
boolean0 = fDistribution0.isSupportUpperBoundInclusive()
double1 = fDistribution0.getNumericalVariance()
double2 = fDistribution0.density((JLong(-2454)))
boolean1 = fDistribution0.isSupportLowerBoundInclusive()
double3 = fDistribution0.probability(Double.NaN, Double.POSITIVE_INFINITY)
double4 = fDistribution0.density(Double.NaN)
double5 = fDistribution0.density(1.6960809230804443)
double6 = fDistribution0.cumulativeProbability(1.6960809230804443)
double7 = fDistribution0.cumulativeProbability((-7.861419797923639E-8))
double8 = fDistribution0.density((-1924.0))
boolean2 = fDistribution0.isSupportLowerBoundInclusive()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test3341', 'FAILING', result)

# Test 2686
# --- translated method: test2686 ---
fDistribution0 = FDistribution(1316.275325, 1.6960809230804443, (-1924.0))
fDistribution0.reseedRandomGenerator((JLong(-2454)))
double0 = fDistribution0.getNumericalVariance()
boolean0 = fDistribution0.isSupportUpperBoundInclusive()
double1 = fDistribution0.getNumericalVariance()
double2 = fDistribution0.density((JLong(-2454)))
boolean1 = fDistribution0.isSupportLowerBoundInclusive()
double3 = fDistribution0.density(Double.NaN)
double4 = fDistribution0.density(1.6960809230804443)
double5 = fDistribution0.cumulativeProbability(1.6960809230804443)
double6 = fDistribution0.cumulativeProbability((-7.861419797923639E-8))
double7 = fDistribution0.density((-1924.0))
boolean2 = fDistribution0.isSupportLowerBoundInclusive()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test2686', 'FAILING', result)

# Test 2568
# --- translated method: test2568 ---
fDistribution0 = FDistribution(1946.49111036, 4685.9196004)
double0 = fDistribution0.sample()
double1 = fDistribution0.sample()
double2 = fDistribution0.getSupportLowerBound()
double3 = fDistribution0.sample()
double4 = fDistribution0.cumulativeProbability(1946.49111036)
double5 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY
double6 = fDistribution0.getNumericalVariance()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test2568', 'FAILING', result)

# Test 2171
# --- translated method: test2171 ---
fDistribution0 = FDistribution(1946.49111036, 4685.9196004)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.sample()
double2 = fDistribution0.sample()
double3 = fDistribution0.getSupportLowerBound()
double4 = fDistribution0.sample()
double5 = fDistribution0.cumulativeProbability(1946.49111036)
double6 = fDistribution0.getNumericalVariance()
double7 = fDistribution0.inverseCumulativeProbability(0.0)
double8 = fDistribution0.density(1627.0)
double9 = fDistribution0.getDenominatorDegreesOfFreedom()
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double10 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY
fDistribution0.reseedRandomGenerator(JLong(156))
double11 = fDistribution0.density(4685.9196004)
double12 = fDistribution0.density(0.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test2171', 'FAILING', result)

# Test 3415
# --- translated method: test3415 ---
fDistribution0 = FDistribution(1946.49111036, 4685.9196004)
double0 = fDistribution0.sample()
double1 = fDistribution0.sample()
double2 = fDistribution0.getSupportLowerBound()
double3 = fDistribution0.sample()
double4 = fDistribution0.cumulativeProbability(1946.49111036)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test3415', 'FAILING', result)

# Test 20
# --- translated method: test20 ---
fDistribution0 = FDistribution(1.7636451721191406, 1.7636451721191406, 1.7636451721191406)
double0 = fDistribution0.density(1.7636451721191406)
double1 = fDistribution0.density(1.7636451721191406)
double2 = fDistribution0.density(1.7636451721191406)
double3 = fDistribution0.density(1.7636451721191406)
double4 = fDistribution0.getNumericalVariance()
double5 = fDistribution0.density(Double.NaN)
fDistribution0.reseedRandomGenerator((JLong(-1121)))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test20', 'FAILING', result)

# Test 898
# --- translated method: test898 ---
fDistribution0 = FDistribution(627.1265751259, 627.1265751259)
double0 = fDistribution0.sample()
double1 = fDistribution0.cumulativeProbability(627.1265751259)
fDistribution0.reseedRandomGenerator(JLong(0))
fDistribution0.reseedRandomGenerator(JLong(2466))
double2 = fDistribution0.probability(0.0, 627.1265751259)
double3 = fDistribution0.sample()
double4 = fDistribution0.density(1969.097192699182)
fDistribution0.reseedRandomGenerator(JLong(1863))
fDistribution0.reseedRandomGenerator(JLong(1863))
double5 = fDistribution0.density((-930.0))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test898', 'FAILING', result)

# Test 533
# --- translated method: test533 ---
fDistribution0 = FDistribution(1346.0, 1346.0)
double0 = fDistribution0.probability(1346.0, 1346.0)
double1 = fDistribution0.density(0.0)
double2 = fDistribution0.probability((-3171.6162834599), 6.319146317890346E-8)
fDistribution0.reseedRandomGenerator(JLong(1932))
double3 = fDistribution0.density(JLong(1932))
fDistribution0.reseedRandomGenerator(JLong(0))
double4 = fDistribution0.density((-303.0))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test533', 'FAILING', result)

# Test 583
# --- translated method: test583 ---
fDistribution0 = FDistribution(1346.0, 1346.0)
double0 = fDistribution0.probability(1346.0, 1346.0)
double1 = fDistribution0.density(0.0)
double2 = fDistribution0.probability((-3171.6162834599), 6.319146317890346E-8)
fDistribution0.reseedRandomGenerator(JLong(1932))
fDistribution0.reseedRandomGenerator((JLong(-1)))
double3 = fDistribution0.sample()
double4 = fDistribution0.density(JLong(1300))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test583', 'FAILING', result)

# Test 100
# --- translated method: test100 ---
fDistribution0 = FDistribution(54.3132426, 0.5, 0.5)
double0 = fDistribution0.sample()
double1 = fDistribution0.density(1.3438240331106108E-153)
double2 = fDistribution0.getNumericalVariance()
double3 = fDistribution0.cumulativeProbability(0.5)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test100', 'FAILING', result)

# Test 52
# --- translated method: test52 ---
fDistribution0 = FDistribution(627.1265751259, 627.1265751259)
double0 = fDistribution0.sample()
double1 = fDistribution0.cumulativeProbability(627.1265751259)
fDistribution0.reseedRandomGenerator(JLong(0))
fDistribution0.reseedRandomGenerator(JLong(2466))
double2 = fDistribution0.probability(0.0, 627.1265751259)
double3 = fDistribution0.sample()
double4 = fDistribution0.density(1969.097192699182)
fDistribution0.reseedRandomGenerator(JLong(1863))
double5 = fDistribution0.density((-930.0))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test52', 'FAILING', result)

# Test 604
# --- translated method: test604 ---
well44497a0 = Well44497a()
int0 = well44497a0.nextInt()
well44497a0.setSeed((JLong(-889)))
fDistribution0 = FDistribution(well44497a0, 119.116, 1763.6638896548427, 0.5478278398513794)
long0 = well44497a0.nextLong()
double0 = fDistribution0.getSupportLowerBound()
double1 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY
double2 = fDistribution0.density(2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test604', 'FAILING', result)

# Test 38
# --- translated method: test38 ---
well44497a0 = Well44497a(1)
int0 = well44497a0.nextInt()
well44497a0.setSeed((JLong(-889)))
fDistribution0 = FDistribution(well44497a0, 119.116, 1763.6638896548427, 0.5478278398513794)
long0 = well44497a0.nextLong()
double0 = fDistribution0.getSupportLowerBound()
double1 = well44497a0.nextGaussian()
double2 = fDistribution0.density(2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test38', 'FAILING', result)

# Test 2075
# --- translated method: test2075 ---
well19937c0 = Well19937c()
fDistribution0 = FDistribution(well19937c0, 2.2557363510131836, 2.2557363510131836, 0.0)
double0 = fDistribution0.cumulativeProbability(2.2557363510131836)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test2075', 'FAILING', result)

# Test 86
# --- translated method: test86 ---
well19937c0 = Well19937c()
boolean0 = well19937c0.nextBoolean()
fDistribution0 = FDistribution(well19937c0, 2.2557363510131836, 2.2557363510131836, 0.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test86', 'FAILING', result)

# Test 1914
# --- translated method: test1914 ---
fDistribution0 = FDistribution(2774.411269708242, 2774.411269708242)
double0 = fDistribution0.sample()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test1914', 'FAILING', result)

# Test 1085
# --- translated method: test1085 ---
well1024a0 = Well1024a(0)
fDistribution0 = FDistribution(well1024a0, 767.586182422314, 767.586182422314, 0.0)
int0 = well1024a0.nextInt()
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test1085', 'FAILING', result)

# Test 270
# --- translated method: test270 ---
fDistribution0 = FDistribution(1309.39, 1309.39)
double0 = fDistribution0.density(1309.39)
double1 = fDistribution0.sample()
well1024a0 = Well1024a()
double2 = well1024a0.nextGaussian()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test270', 'FAILING', result)

# Test 86
# --- translated method: test86_dup1 ---
well1024a0 = Well1024a(0)
fDistribution0 = FDistribution(well1024a0, 786.8, 786.8, 0.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test86', 'FAILING', result)

# Test 1453
# --- translated method: test1453 ---
fDistribution0 = FDistribution(4521.8311109, 4521.8311109)
double0 = fDistribution0.density(4521.8311109)
fDistribution0.reseedRandomGenerator(JLong(1812433242))
double1 = fDistribution0.inverseCumulativeProbability(1.0E-9)
double2 = fDistribution0.getNumericalVariance()
double3 = fDistribution0.getNumericalVariance()
double4 = fDistribution0.density(4521.8311109)
double5 = fDistribution0.cumulativeProbability(0.9972378635396516)
double6 = fDistribution0.density(Double.NaN)
double7 = fDistribution0.getNumericalVariance()
#double8 = fDistribution0.getSolverAbsoluteAccuracy()
double9 = fDistribution0.getSupportLowerBound()
double10 = fDistribution0.getSupportLowerBound()
double11 = fDistribution0.density(JLong(1812433242))
#double12 = fDistribution0.getSolverAbsoluteAccuracy()
double13 = fDistribution0.getSupportLowerBound()
double14 = fDistribution0.getNumericalVariance()
boolean0 = fDistribution0.isSupportUpperBoundInclusive()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test1453', 'FAILING', result)

# Test 1201
# --- translated method: test1201 ---
fDistribution0 = FDistribution(3.9039430048314956, 3.9039430048314956, 3.9039430048314956)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.density(Double.NaN)
double2 = fDistribution0.density(3.9039430048314956)
double3 = fDistribution0.sample()
double4 = fDistribution0.probability(1.0E-9, 374.9349)
double5 = fDistribution0.sample()
fDistribution0.reseedRandomGenerator((JLong(-4964)))
double6 = fDistribution0.getNumericalVariance()
double7 = fDistribution0.cumulativeProbability(2.50909423828125)
double8 = fDistribution0.density(1870.4136524)
double9 = fDistribution0.getNumericalVariance()
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double10 = fDistribution0.density(2.50909423828125)
double11 = fDistribution0.density(0.999973358391481)
double12 = fDistribution0.density((-441.7109382625403))
double13 = fDistribution0.getNumericalVariance()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test1201', 'FAILING', result)

# Test 6223
# --- translated method: test6223 ---
fDistribution0 = FDistribution(2682.66, 2682.66, 0.0)
double0 = fDistribution0.cumulativeProbability(0.678628327046453)
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double1 = fDistribution0.sample()
double2 = fDistribution0.getNumericalVariance()
double3 = fDistribution0.density(0.678628327046453)
fDistribution1 = FDistribution(1.0E-9, 0.001494955545982591, 7.04484738199541E-24)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution1, 0.0)
__record_result__('test6223', 'FAILING', result)

# Test 2225
# --- translated method: test2225 ---
fDistribution0 = FDistribution(2682.66, 2682.66, 0.0)
double0 = fDistribution0.cumulativeProbability(0.678628327046453)
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double1 = fDistribution0.sample()
double2 = fDistribution0.density(1675.240635)
double3 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY
double4 = fDistribution0.sample()
double5 = fDistribution0.getNumericalVariance()
fDistribution0.reseedRandomGenerator(JLong(2808))
double6 = fDistribution0.getSupportUpperBound()
double7 = fDistribution0.getSupportLowerBound()
double8 = fDistribution0.density(0.001494955545982591)
double9 = fDistribution0.getNumericalMean()
double10 = fDistribution0.probability((-1604.25089881), 0.2035738991869726)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test2225', 'FAILING', result)

# Test 5603
# --- translated method: test5603 ---
fDistribution0 = FDistribution(1328.008, 1328.008, 1328.008)
boolean0 = fDistribution0.isSupportUpperBoundInclusive()
double0 = fDistribution0.density(1328.008)
double1 = fDistribution0.sample()
boolean1 = fDistribution0.isSupportLowerBoundInclusive()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test5603', 'FAILING', result)

# Test 20
# --- translated method: test20_dup1 ---
fDistribution0 = FDistribution(2682.66, 2682.66, 0.0)
double0 = fDistribution0.cumulativeProbability(0.0)
double1 = fDistribution0.cumulativeProbability(4.0)
double2 = fDistribution0.density(1675.240635)
double3 = fDistribution0.cumulativeProbability(1675.240635)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test20', 'FAILING', result)

# Test 3465
# --- translated method: test3465 ---
fDistribution0 = FDistribution(2682.66, 2682.66, 0.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test3465', 'FAILING', result)

# Test 92
# --- translated method: test92 ---
well1024a0 = Well1024a()
fDistribution0 = FDistribution(well1024a0, 4277.031748517811, 4277.031748517811, 4277.031748517811)
double0 = fDistribution0.density(1408.5966553133)
long0 = well1024a0.nextLong()
double1 = well1024a0.nextGaussian()
int0 = well1024a0.nextInt()
double2 = fDistribution0.density(0.022212404757738113)
double3 = fDistribution0.density(4277.031748517811)
double4 = fDistribution0.getNumericalVariance()
double5 = fDistribution0.getNumericalVariance()
double6 = fDistribution0.getNumeratorDegreesOfFreedom()
double7 = fDistribution0.getNumericalVariance()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test92', 'FAILING', result)

# Test 463
# --- translated method: test463 ---
fDistribution0 = FDistribution(1.021716833114624, 1.021716833114624, (-1914.15))
double0 = fDistribution0.density(1.021716833114624)
double1 = fDistribution0.probability((-1914.15), 1321.35)
boolean0 = fDistribution0.isSupportConnected()
double2 = fDistribution0.density(0.15809512720988733)
double3 = fDistribution0.getNumericalVariance()
double4 = fDistribution0.getNumericalVariance()
double5 = fDistribution0.cumulativeProbability(0.0)
double6 = fDistribution0.cumulativeProbability(1321.35)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test463', 'FAILING', result)

# Test 484
# --- translated method: test484 ---
fDistribution0 = FDistribution(1999.7, 1999.7, 1999.7)
double0 = fDistribution0.density((-9.374695893307895E158))
double1 = fDistribution0.density(300.7)
double2 = fDistribution0.getNumericalVariance()
double3 = fDistribution0.probability(0.0, 0.0)
double4 = fDistribution0.cumulativeProbability(0.0)
fDistribution0.reseedRandomGenerator(JLong(717))
boolean0 = fDistribution0.isSupportUpperBoundInclusive()
double5 = fDistribution0.sample()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test484', 'FAILING', result)

# Test 10
# --- translated method: test10 ---
fDistribution0 = FDistribution(1999.7, 1999.7, 1999.7)
double0 = fDistribution0.density((-9.374695893307895E158))
double1 = fDistribution0.density(300.7)
double2 = fDistribution0.getNumericalVariance()
double3 = fDistribution0.probability(0.0, 0.0)
double4 = fDistribution0.cumulativeProbability(0.0)
boolean0 = fDistribution0.isSupportUpperBoundInclusive()
double5 = fDistribution0.sample()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test10', 'FAILING', result)

# Test 96
# --- translated method: test96 ---
fDistribution0 = FDistribution(0.48430514335632324, 0.48430514335632324)
double0 = fDistribution0.probability(0.48430514335632324, 0.48430514335632324)
double1 = fDistribution0.density(738.77)
double2 = fDistribution0.sample()
#double3 = fDistribution0.getSolverAbsoluteAccuracy()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test96', 'FAILING', result)

# Test 4746
# --- translated method: test4746 ---
fDistribution0 = FDistribution(1305.73626872205, 1305.73626872205)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.inverseCumulativeProbability(0.0)
double2 = fDistribution0.probability(0.0, 0.0)
double3 = fDistribution0.cumulativeProbability(1305.73626872205)
double4 = fDistribution0.sample()
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double5 = fDistribution0.getNumericalVariance()
double6 = fDistribution0.density(0.0030798934611478436)
fDistribution1 = FDistribution(1.0E-6, 1.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test4746', 'FAILING', result)

# Test 5039
# --- translated method: test5039 ---
fDistribution0 = FDistribution(1305.73626872205, 1305.73626872205)
double0 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY
double1 = fDistribution0.density(1305.73626872205)
double2 = fDistribution0.inverseCumulativeProbability(0.0)
double3 = fDistribution0.probability(0.0, 0.0)
double4 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY
double5 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY
double6 = fDistribution0.probability(1.0E-6, 1.0722227359663754)
double7 = fDistribution0.density(1.0)
double8 = fDistribution0.sample()
fDistribution1 = FDistribution(1.0744299933949186, 1305.73626872205, 1.3512416240965817)
fDistribution2 = FDistribution(0.5, 0.0797421783208847, 1.0744299933949186)
double9 = fDistribution0.sample()
double10 = fDistribution1.sample()
boolean0 = fDistribution2.isSupportLowerBoundInclusive()
double11 = fDistribution1.getNumericalVariance()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution1, 0.0)
__record_result__('test5039', 'FAILING', result)

# Test 4643
# --- translated method: test4643 ---
fDistribution0 = FDistribution(1305.73626872205, 1305.73626872205)
double0 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY
double1 = fDistribution0.density(1305.73626872205)
double2 = fDistribution0.inverseCumulativeProbability(0.0)
double3 = fDistribution0.probability(0.0, 0.0)
double4 = fDistribution0.cumulativeProbability(1305.73626872205)
double5 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY
double6 = fDistribution0.probability(1.0E-6, 1.0722227359663754)
double7 = fDistribution0.density(1.0)
double8 = fDistribution0.sample()
fDistribution1 = FDistribution(1.0744299933949186, 1305.73626872205, 1.3512416240965817)
fDistribution2 = FDistribution(0.5, 0.0797421783208847, 1.0744299933949186)
double9 = fDistribution1.sample()
boolean0 = fDistribution2.isSupportLowerBoundInclusive()
double10 = fDistribution1.getNumericalVariance()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution1, 0.0)
__record_result__('test4643', 'FAILING', result)

# Test 4562
# --- translated method: test4562 ---
fDistribution0 = FDistribution(1305.73626872205, 1305.73626872205)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.density((-1.0))
double2 = fDistribution0.probability(0.0, 0.0)
double3 = fDistribution0.cumulativeProbability(1305.73626872205)
double4 = fDistribution0.cumulativeProbability(Double.POSITIVE_INFINITY)
double5 = fDistribution0.sample()
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double6 = fDistribution0.getNumericalVariance()
double7 = fDistribution0.density(1305.73626872205)
double8 = fDistribution0.cumulativeProbability(1305.73626872205)
double9 = fDistribution0.cumulativeProbability((-91.206310623))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test4562', 'FAILING', result)

# Test 3807
# --- translated method: test3807 ---
fDistribution0 = FDistribution(1305.73626872205, 1305.73626872205)
double0 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY
double1 = fDistribution0.inverseCumulativeProbability(0.0)
double2 = fDistribution0.probability(0.0, 0.0)
double3 = fDistribution0.cumulativeProbability(1305.73626872205)
double4 = fDistribution0.sample()
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double5 = fDistribution0.getNumericalVariance()
#double6 = fDistribution0.getSolverAbsoluteAccuracy()
double7 = fDistribution0.sample()
double8 = fDistribution0.density(0.0)
boolean1 = fDistribution0.isSupportLowerBoundInclusive()
double9 = fDistribution0.cumulativeProbability(1.018321747921858)
well1024a0 = Well1024a(JLong(1842))
long0 = well1024a0.nextLong()
well1024a0.setSeed(JLong(2771))
double10 = fDistribution0.getSupportLowerBound()
boolean2 = fDistribution0.isSupportLowerBoundInclusive()
fDistribution1 = FDistribution(1.027327241850494E16, 1.018321747921858, 1.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution1, 0.0)
__record_result__('test3807', 'FAILING', result)

# Test 3330
# --- translated method: test3330 ---
fDistribution0 = FDistribution(0.5238267183303833, 0.5238267183303833)
double0 = fDistribution0.inverseCumulativeProbability(0.5238267183303833)
double1 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY
double2 = fDistribution0.cumulativeProbability(0.5238267183303833)
well512a0 = Well512a()
double3 = fDistribution0.cumulativeProbability((-2131.0))
double4 = fDistribution0.sample()
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double5 = fDistribution0.getNumericalVariance()
double6 = fDistribution0.density((-2131.0))
well1024a0 = Well1024a()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test3330', 'FAILING', result)

# Test 391
# --- translated method: test391 ---
fDistribution0 = FDistribution(1305.73626872205, 1305.73626872205)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.inverseCumulativeProbability(0.0)
double2 = fDistribution0.probability(0.0, 0.0)
double3 = fDistribution0.cumulativeProbability(1305.73626872205)
double4 = fDistribution0.sample()
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double5 = fDistribution0.getNumericalVariance()
#double6 = fDistribution0.getSolverAbsoluteAccuracy()
double7 = fDistribution0.sample()
boolean1 = fDistribution0.isSupportLowerBoundInclusive()
double8 = fDistribution0.cumulativeProbability(0.0)
well1024a0 = Well1024a(JLong(1216))
well1024a0.setSeed(JLong(1842))
double9 = fDistribution0.getSupportLowerBound()
boolean2 = fDistribution0.isSupportLowerBoundInclusive()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test391', 'FAILING', result)

# Test 462
# --- translated method: test462 ---
fDistribution0 = FDistribution(1.3064749115929298E-8, 1.3064749115929298E-8, 0.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test462', 'FAILING', result)

# Test 1560
# --- translated method: test1560 ---
fDistribution0 = FDistribution(1883.2657551906798, 1883.2657551906798, 1883.2657551906798)
double0 = fDistribution0.density(1883.2657551906798)
double1 = fDistribution0.density(690.13757277084)
double2 = fDistribution0.sample()
boolean0 = fDistribution0.isSupportConnected()
double3 = fDistribution0.getSupportUpperBound()
double4 = fDistribution0.getNumericalMean()
double5 = fDistribution0.density((-1241.7898))
double6 = fDistribution0.getNumericalVariance()
boolean1 = fDistribution0.isSupportConnected()
double7 = fDistribution0.getNumericalVariance()
double8 = fDistribution0.getSupportUpperBound()
double9 = fDistribution0.density(3756.937890650977)
double10 = fDistribution0.cumulativeProbability(0.0021318863143639437)
fDistribution1 = FDistribution(1707.2, 1.1416431795388065)
boolean2 = fDistribution1.isSupportLowerBoundInclusive()
double11 = fDistribution1.cumulativeProbability(0.0)
double12 = fDistribution1.density(Double.POSITIVE_INFINITY)
double13 = fDistribution0.getNumeratorDegreesOfFreedom()
double14 = fDistribution1.getNumeratorDegreesOfFreedom()
double15 = fDistribution1.getSupportLowerBound()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution1, 0.0)
__record_result__('test1560', 'FAILING', result)

# Test 1666
# --- translated method: test1666 ---
fDistribution0 = FDistribution(1883.2657551906798, 1883.2657551906798, 0.1246747374534607)
double0 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY
double1 = fDistribution0.density(690.13757277084)
double2 = fDistribution0.density(2.3414841777613345E-218)
double3 = fDistribution0.sample()
double4 = fDistribution0.probability((-4720.0), (-4720.0))
double5 = fDistribution0.getSupportLowerBound()
double6 = fDistribution0.getNumericalMean()
double7 = fDistribution0.density(0.7170437078328349)
double8 = fDistribution0.cumulativeProbability(6.645882639165159E-11)
boolean0 = fDistribution0.isSupportConnected()
double9 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY
double10 = fDistribution0.density(7.924242330665303E89)
double11 = fDistribution0.getDenominatorDegreesOfFreedom()
double12 = fDistribution0.getNumeratorDegreesOfFreedom()
double13 = fDistribution0.getNumericalVariance()
boolean1 = fDistribution0.isSupportConnected()
#double14 = fDistribution0.getSolverAbsoluteAccuracy()
double15 = fDistribution0.getDenominatorDegreesOfFreedom()
fDistribution1 = FDistribution(1.1416431795388065, 2392.1058)
double16 = fDistribution1.getNumericalMean()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution1, 0.0)
__record_result__('test1666', 'FAILING', result)

# Test 1502
# --- translated method: test1502 ---
fDistribution0 = FDistribution(1883.2657551906798, 1883.2657551906798, 0.1246747374534607)
double0 = fDistribution0.density(1883.2657551906798)
double1 = fDistribution0.density(690.13757277084)
double2 = fDistribution0.probability(0.0, 690.13757277084)
double3 = fDistribution0.density(2.3414841777613345E-218)
double4 = fDistribution0.sample()
double5 = fDistribution0.density(1.0752866286265943)
double6 = fDistribution0.probability((-4720.0), (-4720.0))
double7 = fDistribution0.getSupportLowerBound()
double8 = fDistribution0.getNumericalMean()
double9 = fDistribution0.density(1.0480012038435937)
double10 = fDistribution0.cumulativeProbability(4.922695614571428)
boolean0 = fDistribution0.isSupportConnected()
double11 = fDistribution0.getDenominatorDegreesOfFreedom()
double12 = fDistribution0.getNumeratorDegreesOfFreedom()
double13 = fDistribution0.getNumericalVariance()
boolean1 = fDistribution0.isSupportConnected()
#double14 = fDistribution0.getSolverAbsoluteAccuracy()
boolean2 = fDistribution0.isSupportLowerBoundInclusive()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test1502', 'FAILING', result)

# Test 1378
# --- translated method: test1378 ---
fDistribution0 = FDistribution(1883.2657551906798, 1883.2657551906798, 0.1246747374534607)
double0 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY
double1 = fDistribution0.density(690.13757277084)
double2 = fDistribution0.density(2.3414841777613345E-218)
double3 = fDistribution0.sample()
double4 = fDistribution0.probability((-4720.0), (-4720.0))
double5 = fDistribution0.getSupportLowerBound()
double6 = fDistribution0.getNumericalMean()
double7 = fDistribution0.density(0.7170437078328349)
double8 = fDistribution0.cumulativeProbability(6.645882639165159E-11)
boolean0 = fDistribution0.isSupportConnected()
double9 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY
double10 = fDistribution0.density(7.924242330665303E89)
double11 = fDistribution0.getDenominatorDegreesOfFreedom()
double12 = fDistribution0.getNumeratorDegreesOfFreedom()
double13 = fDistribution0.getNumericalVariance()
boolean1 = fDistribution0.isSupportConnected()
#double14 = fDistribution0.getSolverAbsoluteAccuracy()
boolean2 = fDistribution0.isSupportLowerBoundInclusive()
boolean3 = fDistribution0.isSupportLowerBoundInclusive()
double15 = fDistribution0.getNumericalVariance()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test1378', 'FAILING', result)

# Test 272
# --- translated method: test272_dup1 ---
fDistribution0 = FDistribution(1883.2657551906798, 1883.2657551906798, 0.1246747374534607)
double0 = fDistribution0.density(1883.2657551906798)
double1 = fDistribution0.density(690.13757277084)
double2 = fDistribution0.density(2.3414841777613345E-218)
double3 = fDistribution0.sample()
double4 = fDistribution0.probability((-4720.0), (-4720.0))
double5 = fDistribution0.getSupportLowerBound()
double6 = fDistribution0.getNumericalMean()
double7 = fDistribution0.density(1.0480012038435937)
double8 = fDistribution0.cumulativeProbability(4.922695614571428)
boolean0 = fDistribution0.isSupportConnected()
double9 = fDistribution0.getDenominatorDegreesOfFreedom()
double10 = fDistribution0.getNumeratorDegreesOfFreedom()
double11 = fDistribution0.getNumericalVariance()
boolean1 = fDistribution0.isSupportConnected()
#double12 = fDistribution0.getSolverAbsoluteAccuracy()
boolean2 = fDistribution0.isSupportLowerBoundInclusive()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test272', 'FAILING', result)

# Test 32
# --- translated method: test32 ---
fDistribution0 = FDistribution(1820.748152983, 1820.748152983)
double0 = fDistribution0.cumulativeProbability((-1248.0))
double1 = fDistribution0.density(93.763002)
double2 = fDistribution0.cumulativeProbability(0.0)
double3 = fDistribution0.inverseCumulativeProbability(7.873970951802825E-104)
double4 = fDistribution0.inverseCumulativeProbability(0.0)
double5 = fDistribution0.density(0.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test32', 'FAILING', result)

# Test 1192
# --- translated method: test1192 ---
well44497b0 = Well44497b(JLong(0))
byteArray0 = JArray(JByte)(5)
byteArray0[0] = JByte((-65))
byteArray0[1] = JByte(44)
byteArray0[2] = JByte(118)
byteArray0[3] = JByte(0)
byteArray0[4] = JByte((-71))
well44497b0.nextBytes(byteArray0)
well44497b0.nextBytes(byteArray0)
float0 = well44497b0.nextFloat()
well44497b0.nextBytes(byteArray0)
fDistribution0 = FDistribution(well44497b0, 1057.845, 2867.223116857, 0.0)
well44497b0.setSeed(JInt(JByte((-65))))
double0 = well44497b0.nextGaussian()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, JLong(0))
__record_result__('test1192', 'FAILING', result)

# Test 8
# --- translated method: test8 ---
well44497b0 = Well44497b(JLong(0))
byteArray0 = JArray(JByte)(5)
byteArray0[0] = JByte((-65))
byteArray0[1] = JByte(44)
byteArray0[2] = JByte(118)
byteArray0[3] = JByte(0)
byteArray0[4] = JByte((-71))
well44497b0.nextBytes(byteArray0)
float0 = well44497b0.nextFloat()
well44497b0.nextBytes(byteArray0)
fDistribution0 = FDistribution(well44497b0, 1057.845, 2867.223116857, 0.0)
well44497b0.setSeed(JInt(JByte((-65))))
double0 = well44497b0.nextGaussian()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, JLong(0))
__record_result__('test8', 'FAILING', result)

# Test 2028
# --- translated method: test2028 ---
fDistribution0 = FDistribution(2638.275391, 2638.275391)
fDistribution0.reseedRandomGenerator(JLong(0))
double0 = fDistribution0.cumulativeProbability(1.0E-9)
double1 = fDistribution0.getNumericalVariance()
double2 = fDistribution0.sample()
double3 = fDistribution0.density(2638.275391)
double4 = fDistribution0.density(2638.275391)
double5 = fDistribution0.getSupportLowerBound()
double6 = fDistribution0.getNumericalVariance()
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double7 = fDistribution0.density(0.5)
double8 = fDistribution0.density((-1126.0948))
boolean1 = fDistribution0.isSupportLowerBoundInclusive()
double9 = fDistribution0.getSupportUpperBound()
double10 = fDistribution0.getNumericalVariance()
fDistribution1 = FDistribution(2403.0, 0.0015201725078818182, 23847.063284051917)
double11 = fDistribution1.getSupportLowerBound()
double12 = fDistribution0.cumulativeProbability(0.0015201725078818182)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test2028', 'FAILING', result)

# Test 1220
# --- translated method: test1220 ---
fDistribution0 = FDistribution(2638.275391, 3423.002155)
fDistribution0.reseedRandomGenerator(JLong(0))
double0 = fDistribution0.density((-1480.05945556236))
double1 = fDistribution0.cumulativeProbability((-1480.05945556236))
double2 = fDistribution0.getNumericalVariance()
double3 = fDistribution0.density(3423.002155)
double4 = fDistribution0.density(3423.002155)
double5 = fDistribution0.getSupportLowerBound()
double6 = fDistribution0.getNumericalVariance()
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test1220', 'FAILING', result)

# Test 1809
# --- translated method: test1809_dup1 ---
fDistribution0 = FDistribution(0.5, 0.5)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.getSupportUpperBound()
double2 = fDistribution0.density(Double.POSITIVE_INFINITY)
double3 = fDistribution0.getDenominatorDegreesOfFreedom()
double4 = fDistribution0.getSupportUpperBound()
boolean0 = fDistribution0.isSupportUpperBoundInclusive()
double5 = fDistribution0.sample()
double6 = fDistribution0.cumulativeProbability((-2796.85747134))
double7 = fDistribution0.probability(1.4954928881576769E-117, 0.6787578402650871)
fDistribution1 = FDistribution(2314.4554, 1.0E-6)
double8 = fDistribution1.getNumericalVariance()
well1024a0 = Well1024a()
well1024a1 = Well1024a(JInt(JByte((-43))))
byteArray0 = JArray(JByte)(5)
byteArray0[0] = JByte((-46))
byteArray0[1] = JByte((-43))
byteArray0[2] = JByte((-43))
byteArray0[3] = JByte((-43))
byteArray0[4] = JByte((-46))
well1024a1.nextBytes(byteArray0)
double9 = fDistribution0.cumulativeProbability((-841.8971655))
double10 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution1, 0.0)
__record_result__('test1809', 'FAILING', result)

# Test 16
# --- translated method: test16 ---
well1024a0 = Well1024a()
float0 = well1024a0.nextFloat()
float1 = well1024a0.nextFloat()
fDistribution0 = FDistribution(well1024a0, 4.0, 4.0, 2806.9)
double0 = fDistribution0.sample()
double1 = fDistribution0.getDenominatorDegreesOfFreedom()
double2 = fDistribution0.cumulativeProbability((-2344.44885))
double3 = fDistribution0.getSupportLowerBound()
double4 = fDistribution0.density(478.39)
double5 = fDistribution0.sample()
double6 = well1024a0.nextGaussian()
double7 = fDistribution0.probability((-1689.0), 0.0)
byteArray0 = JArray(JByte)(8)
byteArray0[0] = JByte((-41))
byteArray0[1] = JByte((-116))
byteArray0[2] = JByte((-60))
byteArray0[3] = JByte((-1))
byteArray0[4] = JByte(0)
byteArray0[5] = JByte(0)
byteArray0[6] = JByte((-46))
byteArray0[7] = JByte(64)
well1024a0.nextBytes(byteArray0)
double8 = fDistribution0.cumulativeProbability(1100.0)
double9 = fDistribution0.getSupportLowerBound()
double10 = fDistribution0.getNumeratorDegreesOfFreedom()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test16', 'FAILING', result)

# Test 1331
# --- translated method: test1331 ---
fDistribution0 = FDistribution(1856.9, 1884.0601556987)
double0 = fDistribution0.sample()
fDistribution0.reseedRandomGenerator((JLong(-2006)))
double1 = fDistribution0.getNumericalVariance()
iSAACRandom0 = ISAACRandom()
double2 = fDistribution0.sample()
double3 = fDistribution0.getNumericalVariance()
fDistribution1 = FDistribution(iSAACRandom0, 0.00214656033652471, 0.9743764635546194, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution1, 0.0)
__record_result__('test1331', 'FAILING', result)

# Test 2043
# --- translated method: test2043 ---
intArray0 = JArray(JInt)(7)
intArray0[1] = 1
intArray0[2] = 105
intArray0[3] = 1
intArray0[4] = 690
intArray0[5] = 890
intArray0[6] = 136
fDistribution0 = FDistribution(433.791743748674, 1)
double0 = fDistribution0.sample()
fDistribution0.reseedRandomGenerator(690)
double1 = fDistribution0.getNumericalVariance()
iSAACRandom0 = ISAACRandom()
double2 = fDistribution0.sample()
double3 = fDistribution0.getNumericalVariance()
fDistribution1 = FDistribution(iSAACRandom0, 136, 1.0E-9, 4883.8708)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution1, 0.0)
__record_result__('test2043', 'FAILING', result)

# Test 2030
# --- translated method: test2030 ---
fDistribution0 = FDistribution(3691.0, 3691.0, (-479.7232249))
double0 = fDistribution0.density(3691.0)
fDistribution1 = FDistribution(3691.0, 2.9606109239660686E8)
double1 = fDistribution1.sample()
double2 = fDistribution1.getNumericalVariance()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test2030', 'FAILING', result)

# Test 1784
# --- translated method: test1784 ---
fDistribution0 = FDistribution(2.510812179067931E-272, 2.510812179067931E-272, 0.0)
double0 = fDistribution0.cumulativeProbability(488.01757539351)
double1 = fDistribution0.density(1.1333115551119572)
double2 = fDistribution0.getDenominatorDegreesOfFreedom()
double3 = fDistribution0.getSupportLowerBound()
#double4 = fDistribution0.getSolverAbsoluteAccuracy()
#double5 = fDistribution0.getSolverAbsoluteAccuracy()
double6 = fDistribution0.getNumericalMean()
double7 = fDistribution0.probability(2.510812179067931E-272, 0.5000000000000293)
double8 = fDistribution0.probability((-2160.4243672331118), 0.49999999999997063)
double9 = fDistribution0.density(0.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test1784', 'FAILING', result)

# Test 1513
# --- translated method: test1513 ---
fDistribution0 = FDistribution(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
double0 = fDistribution0.density(6.39485115791896E288)
double1 = fDistribution0.cumulativeProbability((-833.4128637495246))
double2 = fDistribution0.density(Double.POSITIVE_INFINITY)
double3 = fDistribution0.getDenominatorDegreesOfFreedom()
double4 = fDistribution0.getSupportLowerBound()
#double5 = fDistribution0.getSolverAbsoluteAccuracy()
#double6 = fDistribution0.getSolverAbsoluteAccuracy()
double7 = fDistribution0.getNumericalMean()
double8 = fDistribution0.probability((-1.0), 0.0)
double9 = fDistribution0.probability((-821.6452645424309), 1059.853559261694)
double10 = fDistribution0.density(0.0)
double11 = fDistribution0.density(Double.POSITIVE_INFINITY)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test1513', 'FAILING', result)

# Test 856
# --- translated method: test856 ---
fDistribution0 = FDistribution(2.510812179067931E-272, 2.510812179067931E-272, 0.0)
double0 = fDistribution0.density((-2897.921486753547))
double1 = fDistribution0.density(0.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test856', 'FAILING', result)

# Test 1579
# --- translated method: test1579 ---
fDistribution0 = FDistribution(935.8, 935.8)
double0 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, JLong(0))
__record_result__('test1579', 'FAILING', result)

# Test 600
# --- translated method: test600 ---
fDistribution0 = FDistribution(0.38374656438827515, 1.3469617366790771)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.sample()
double2 = fDistribution0.density(12.76690777181383)
double3 = fDistribution0.getNumericalVariance()
double4 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY
fDistribution1 = FDistribution(1.677721600000582E16, 1222.61, 1222.61)
double5 = fDistribution0.getNumericalVariance()
double6 = fDistribution0.getSupportUpperBound()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution1, 0.0)
__record_result__('test600', 'FAILING', result)

# Test 16
# --- translated method: test16_dup1 ---
fDistribution0 = FDistribution(1.0E-9, 1.0E-9, 1.0E-9)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test16', 'FAILING', result)

# Test 992
# --- translated method: test992 ---
fDistribution0 = FDistribution(1.0E-9, 1.0E-9)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test992', 'FAILING', result)

# Test 914
# --- translated method: test914 ---
fDistribution0 = FDistribution(1.0E-9, 1.0E-9, 0.0)
double0 = fDistribution0.inverseCumulativeProbability(1.0E-9)
double1 = fDistribution0.inverseCumulativeProbability(0.0)
double2 = fDistribution0.getNumericalVariance()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test914', 'FAILING', result)

# Test 1131
# --- translated method: test1131_dup1 ---
fDistribution0 = FDistribution(4581.84108, 4581.84108)
double0 = fDistribution0.sample()
double1 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY
boolean0 = fDistribution0.isSupportConnected()
double2 = fDistribution0.getSupportUpperBound()
double3 = fDistribution0.cumulativeProbability(1.0E-9)
double4 = fDistribution0.density((-849.0))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test1131', 'FAILING', result)

# Test 1063
# --- translated method: test1063 ---
fDistribution0 = FDistribution(3263.0471, 4845.257104389439)
double0 = fDistribution0.sample()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test1063', 'FAILING', result)

# Test 48
# --- translated method: test48_dup1 ---
fDistribution0 = FDistribution(1.0E-9, 1.0E-9, 0.0)
double0 = fDistribution0.inverseCumulativeProbability(0.0)
double1 = fDistribution0.getNumericalVariance()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test48', 'FAILING', result)

# Test 973
# --- translated method: test973 ---
fDistribution0 = FDistribution(1.0E-9, 1.0E-9, 0.0)
double0 = fDistribution0.probability(0.0, 0.0)
double1 = fDistribution0.inverseCumulativeProbability(0.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test973', 'FAILING', result)

# Test 2195
# --- translated method: test2195 ---
fDistribution0 = FDistribution(1656.25, 1656.25, 1656.25)
double0 = fDistribution0.density(1656.25)
double1 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY
double2 = fDistribution0.density((-1614.49444298))
double3 = fDistribution0.density(1.956199868121249E282)
double4 = fDistribution0.getNumericalMean()
double5 = fDistribution0.getNumericalVariance()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test2195', 'FAILING', result)

# Test 1835
# --- translated method: test1835 ---
fDistribution0 = FDistribution(1656.25, 1656.25)
double0 = fDistribution0.density((-695.33100553))
double1 = fDistribution0.cumulativeProbability(1656.25)
double2 = fDistribution0.density(1656.25)
double3 = fDistribution0.sample()
fDistribution0.reseedRandomGenerator(JLong(1646))
double4 = fDistribution0.getNumericalMean()
double5 = fDistribution0.getNumericalVariance()
double6 = fDistribution0.getNumeratorDegreesOfFreedom()
double7 = fDistribution0.density((-695.33100553))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test1835', 'FAILING', result)

# Test 1728
# --- translated method: test1728 ---
fDistribution0 = FDistribution(530.86685, 530.86685, (-196.402))
double0 = fDistribution0.probability((-196.402), 1948.999851)
double1 = fDistribution0.density(530.86685)
well19937a0 = Well19937a()
byteArray0 = JArray(JByte)(7)
byteArray0[0] = JByte((-125))
byteArray0[3] = JByte((-44))
byteArray0[4] = JByte((-1))
byteArray0[5] = JByte((-125))
byteArray0[6] = JByte(0)
well19937a0.nextBytes(byteArray0)
double2 = AbstractRealDistribution.SOLVER_DEFAULT_ABSOLUTE_ACCURACY
double3 = fDistribution0.getNumericalMean()
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double4 = well19937a0.nextGaussian()
int0 = well19937a0.nextInt(1)
boolean1 = fDistribution0.isSupportConnected()
boolean2 = fDistribution0.isSupportLowerBoundInclusive()
fDistribution1 = FDistribution(1.0E-6, JByte(36))
double5 = fDistribution1.getSupportUpperBound()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution1, JByte(0))
__record_result__('test1728', 'FAILING', result)

# Test 4
# --- translated method: test4_dup1 ---
fDistribution0 = FDistribution(1656.25, 1656.25)
double0 = fDistribution0.cumulativeProbability(1656.25)
double1 = fDistribution0.density(1656.25)
double2 = fDistribution0.sample()
fDistribution0.reseedRandomGenerator(JLong(1646))
double3 = fDistribution0.getNumericalMean()
double4 = fDistribution0.getNumericalVariance()
double5 = fDistribution0.getNumeratorDegreesOfFreedom()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test4', 'FAILING', result)

# Test 934
# --- translated method: test934_dup1 ---
fDistribution0 = FDistribution(1.0, 1.0, 1.0)
double0 = fDistribution0.getNumericalVariance()
fDistribution0.reseedRandomGenerator(JLong(0))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test934', 'FAILING', result)

# Test 284
# --- translated method: test284 ---
iSAACRandom0 = ISAACRandom()
intArray0 = JArray(JInt)(7)
intArray0[0] = 0
intArray0[1] = 1495
intArray0[2] = (-1)
intArray0[3] = 1495
intArray0[4] = (-1)
intArray0[5] = (-1)
intArray0[6] = 1004
well44497a0 = Well44497a(intArray0)
float0 = well44497a0.nextFloat()
well44497a1 = Well44497a(JLong(1495))
well44497a1.setSeed(intArray0)
fDistribution0 = FDistribution(iSAACRandom0, 2.6475448608398438, 2386.314181, 733.0)
double0 = fDistribution0.cumulativeProbability(JDouble((-1)))
double1 = fDistribution0.cumulativeProbability((-2508.114))
fDistribution0.reseedRandomGenerator((JLong(-4258)))
double2 = fDistribution0.density((-1582.81398125666))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0)
__record_result__('test284', 'FAILING', result)

# Test 18
# --- translated method: test18 ---
fDistribution0 = FDistribution(272.9, 272.9, 272.9)
double0 = fDistribution0.getNumeratorDegreesOfFreedom()
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
#double1 = fDistribution0.getSolverAbsoluteAccuracy()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test18', 'FAILING', result)

# Test 1876
# --- translated method: test1876 ---
well19937a0 = Well19937a()
fDistribution0 = FDistribution(3.203391672602453E-8, 1.573964437869041E134, (-1.1918070206953359E-228))
double0 = fDistribution0.cumulativeProbability((-514.1263))
fDistribution1 = FDistribution(1.0157477855682373, 1.7329144477844238, 3.115616594184543E-9)
boolean0 = fDistribution1.isSupportConnected()
double1 = fDistribution1.density(Double.POSITIVE_INFINITY)
double2 = fDistribution1.density(1.141090057952)
double3 = fDistribution1.inverseCumulativeProbability(1.0E-9)
double4 = fDistribution1.sample()
double5 = fDistribution0.getNumericalVariance()
double6 = fDistribution1.density(1.0294301092654604E-8)
fDistribution1.reseedRandomGenerator(JLong(642))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test1876', 'FAILING', result)

# Test 265
# --- translated method: test265 ---
well19937a0 = Well19937a()
fDistribution0 = FDistribution(3.203391672602453E-8, 1.573964437869041E134, (-1.1918070206953359E-228))
double0 = fDistribution0.cumulativeProbability((-514.1263))
fDistribution1 = FDistribution(1.0157477855682373, 1.7329144477844238, 3.115616594184543E-9)
boolean0 = fDistribution1.isSupportConnected()
double1 = fDistribution1.density(1.1410900579518277)
double2 = fDistribution1.inverseCumulativeProbability(1.0E-9)
double3 = fDistribution1.sample()
double4 = fDistribution0.getNumericalVariance()
double5 = fDistribution1.density(1.0294301092654604E-8)
fDistribution1.reseedRandomGenerator(JLong(642))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test265', 'FAILING', result)

# Test 985
# --- translated method: test985_dup1 ---
fDistribution0 = FDistribution(1097.4755578401, 1539.212222738748)
double0 = fDistribution0.getSupportLowerBound()
fDistribution0.reseedRandomGenerator(JLong(0))
double1 = fDistribution0.cumulativeProbability(1.0E-9)
double2 = fDistribution0.probability(1097.4755578401, 1539.212222738748)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, JLong(0))
__record_result__('test985', 'FAILING', result)

# Test 420
# --- translated method: test420 ---
fDistribution0 = FDistribution(4.817319356453926E214, 4.817319356453926E214, 4.817319356453926E214)
double0 = fDistribution0.density(4.817319356453926E214)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test420', 'FAILING', result)

# Test 1383
# --- translated method: test1383 ---
fDistribution0 = FDistribution(3994.265, 3994.265)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.density(3994.265)
double2 = fDistribution0.inverseCumulativeProbability(0.0)
double3 = fDistribution0.density(1.0E-9)
double4 = fDistribution0.getNumericalVariance()
#double5 = fDistribution0.getSolverAbsoluteAccuracy()
well44497a0 = Well44497a(1136884512)
fDistribution1 = FDistribution(well44497a0, 3.9335373658569176E-259, 3137.86684799976, (-71.0))
double6 = fDistribution1.density((-71.0))
double7 = fDistribution1.getNumericalVariance()
double8 = fDistribution1.getSupportLowerBound()
double9 = fDistribution1.getNumericalMean()
double10 = fDistribution1.density((-71.0))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test1383', 'FAILING', result)

# Test 1736
# --- translated method: test1736_dup1 ---
fDistribution0 = FDistribution(3994.265, 3994.265)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.density(3994.265)
double2 = fDistribution0.probability((-2436.0), (-2113.6752281176896))
double3 = fDistribution0.sample()
double4 = fDistribution0.density(1.0418918370334358)
fDistribution0.reseedRandomGenerator(JLong(0))
double5 = fDistribution0.density(7.592994169448272E-14)
double6 = FDistribution.DEFAULT_INVERSE_ABSOLUTE_ACCURACY
double7 = fDistribution0.density(7.592994169448272E-14)
double8 = fDistribution0.getSupportLowerBound()
double9 = fDistribution0.getSupportUpperBound()
double10 = fDistribution0.getNumeratorDegreesOfFreedom()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, JLong(0))
__record_result__('test1736', 'FAILING', result)

# Test 997
# --- translated method: test997 ---
fDistribution0 = FDistribution(3994.265, 3994.265)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.density(3994.265)
double2 = fDistribution0.inverseCumulativeProbability(0.0)
double3 = fDistribution0.density(1.0E-9)
double4 = fDistribution0.cumulativeProbability(0.0010031930998139914)
double5 = fDistribution0.density(3137.86684799976)
double6 = fDistribution0.getSupportLowerBound()
double7 = fDistribution0.getSupportUpperBound()
double8 = fDistribution0.getNumeratorDegreesOfFreedom()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test997', 'FAILING', result)

# Test 2114
# --- translated method: test2114 ---
fDistribution0 = FDistribution(4065.797, 402.5161791488298)
boolean0 = fDistribution0.isSupportUpperBoundInclusive()
double0 = fDistribution0.density(1.0E-6)
double1 = fDistribution0.cumulativeProbability(402.5161791488298)
#double2 = fDistribution0.getSolverAbsoluteAccuracy()
double3 = fDistribution0.getSupportLowerBound()
double4 = fDistribution0.density(1.0)
boolean1 = fDistribution0.isSupportUpperBoundInclusive()
double5 = fDistribution0.cumulativeProbability(0.0)
double6 = fDistribution0.getNumeratorDegreesOfFreedom()
boolean2 = fDistribution0.isSupportUpperBoundInclusive()
double7 = fDistribution0.getSupportLowerBound()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test2114', 'FAILING', result)

# Test 1383
# --- translated method: test1383_dup1 ---
fDistribution0 = FDistribution(4065.797, 826.50042129, 402.5161791488298)
boolean0 = fDistribution0.isSupportUpperBoundInclusive()
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.density(32.0)
double2 = fDistribution0.cumulativeProbability(0.15915494309189535)
#double3 = fDistribution0.getSolverAbsoluteAccuracy()
fDistribution1 = FDistribution(826.50042129, 0.09653235263005393, 4065.797)
double4 = fDistribution1.getSupportLowerBound()
double5 = fDistribution0.getNumericalVariance()
boolean1 = fDistribution0.isSupportUpperBoundInclusive()
double6 = fDistribution1.density(0.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution1, 0.0)
__record_result__('test1383', 'FAILING', result)

# Test 1205
# --- translated method: test1205 ---
fDistribution0 = FDistribution(5.724180836308973E-124, 1230.839879)
double0 = fDistribution0.density(5.724180836308973E-124)
double1 = fDistribution0.density(5.724180836308973E-124)
double2 = fDistribution0.density(1230.839879)
double3 = fDistribution0.getNumeratorDegreesOfFreedom()
double4 = fDistribution0.inverseCumulativeProbability(1.9426261544163577E-8)
double5 = fDistribution0.getNumericalVariance()
double6 = fDistribution0.density(1230.839879)
double7 = fDistribution0.density((-831.4877))
double8 = fDistribution0.density((-404.74872422))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test1205', 'FAILING', result)

# Test 1090
# --- translated method: test1090 ---
fDistribution0 = FDistribution(696.0, 901.42560599091)
double0 = fDistribution0.sample()
double1 = fDistribution0.density(1.0965577516112497)
double2 = fDistribution0.sample()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test1090', 'FAILING', result)

# Test 887
# --- translated method: test887 ---
fDistribution0 = FDistribution(739.686512948525, 930.1240432011579)
double0 = fDistribution0.sample()
double1 = fDistribution0.density(1.094223483157714)
double2 = fDistribution0.sample()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test887', 'FAILING', result)

# Test 761
# --- translated method: test761 ---
fDistribution0 = FDistribution(739.686512948525, 901.42560599091)
double0 = fDistribution0.sample()
double1 = fDistribution0.density(1.0949652174359916)
double2 = fDistribution0.sample()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test761', 'FAILING', result)

# Test 964
# --- translated method: test964 ---
# fDistribution0 = FDistribution(1806.486, 1806.486, 0.0)
# boolean0 = fDistribution0.isSupportLowerBoundInclusive()
# double0 = fDistribution0.getNumericalMean()
# well44497b0 = Well44497b(JObject(None, Integer))
# fDistribution1 = FDistribution(well44497b0, 1806.486, 1806.486, 3000.96844030522)
# double1 = fDistribution1.density(1.0E-6)
# boolean1 = fDistribution1.isSupportConnected()
# boolean2 = fDistribution0.isSupportUpperBoundInclusive()
# # Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# # [Defects4J_BugReport_Violation]
# result = oracle_density(fDistribution1, 0.0)
# __record_result__('test964', 'FAILING', result)

# Test 52
# --- translated method: test52_dup2 ---
fDistribution0 = FDistribution(1.695838923802857E-243, 1.695838923802857E-243, 1.695838923802857E-243)
double0 = fDistribution0.getNumericalVariance()
double1 = fDistribution0.probability(2.0, Double.NaN)
double2 = fDistribution0.probability((-757.7), 1.695838923802857E-243)
double3 = fDistribution0.inverseCumulativeProbability(0.0)
double4 = fDistribution0.getSupportUpperBound()
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double5 = fDistribution0.getNumericalMean()
boolean1 = fDistribution0.isSupportConnected()
boolean2 = fDistribution0.isSupportUpperBoundInclusive()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test52', 'FAILING', result)

# Test 346
# --- translated method: test346 ---
fDistribution0 = FDistribution(450.5103428066537, 450.5103428066537, 592.8753)
fDistribution0.reseedRandomGenerator((JLong(-1104)))
double0 = fDistribution0.probability(2.043049589651736E-8, 450.5103428066537)
double1 = fDistribution0.density((-675.61030676149))
double2 = fDistribution0.sample()
boolean0 = fDistribution0.isSupportLowerBoundInclusive()
double3 = fDistribution0.getNumericalVariance()
double4 = fDistribution0.cumulativeProbability(3852.2861216154)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_density(fDistribution0, 0.0)
__record_result__('test346', 'FAILING', result)
