import os, glob, jpype, jpype.imports

# --------- JVM + CLASSPATH SETUP ----------
BUNDLE = r"D:\Masterthesis\d4j\Math-95b-bundle"
JVM11 = r"C:\Program Files\Java\jdk-11\bin\server\jvm.dll"  # ensure Java 11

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

# Source: D:\Masterthesis\evorepair_extracted_tests_out1\Math_73\FailingTests.java

# from java.io import File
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
# from java.net import URL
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
from org.apache.commons.math.analysis import UnivariateRealFunction
from org.apache.commons.math.analysis.polynomials import PolynomialFunction
from org.apache.commons.math.analysis.polynomials import PolynomialFunctionLagrangeForm
from org.apache.commons.math.analysis.polynomials import PolynomialFunctionNewtonForm
from org.apache.commons.math.analysis.polynomials import PolynomialSplineFunction
from org.apache.commons.math.analysis.solvers import BrentSolver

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

BrentSolverClass = JClass("org.apache.commons.math.analysis.solvers.BrentSolver")
univariateClass = BrentSolverClass.class_.getSuperclass()

from jpype import JClass

def _set_double_field_through_hierarchy(obj, field_name, value):
    """
    Try to set a double field on obj by walking up the class hierarchy.
    Silently does nothing if the field is not found.
    """
    clazz = obj.getClass()
    while clazz is not None:
        try:
            f = clazz.getDeclaredField(field_name)
            f.setAccessible(True)
            f.setDouble(obj, float(value))
            return True
        except Exception:
            # Field not on this class; try superclass
            clazz = clazz.getSuperclass()
    # Not found: that's fine, just return False
    return False


def _set_int_field_through_hierarchy(obj, field_name, value):
    """
    Try to set an int field on obj by walking up the class hierarchy.
    Silently does nothing if the field is not found.
    """
    clazz = obj.getClass()
    while clazz is not None:
        try:
            f = clazz.getDeclaredField(field_name)
            f.setAccessible(True)
            f.setInt(obj, int(value))
            return True
        except Exception:
            clazz = clazz.getSuperclass()
    return False


def set_solver_result(solver, result, function_value, iteration_count):
    """
    Python replacement for the protected Java method
    UnivariateRealSolverImpl.setResult(double, double, int).

    It tries to set:
      - 'result'        (double)
      - 'functionValue' (double)
      - 'iterationCount' (int, optional – skipped if missing)
    """
    _set_double_field_through_hierarchy(solver, "result", result)
    _set_double_field_through_hierarchy(solver, "functionValue", function_value)
    # iterationCount is nice-to-have; if the field isn't there, we just skip it
    _set_int_field_through_hierarchy(solver, "iterationCount", iteration_count)

__record_result__('testunknown', 'FAILING', '__no_mut_call_found__')

# Test 14532
# --- translated method: test14532 ---
doubleArray0 = JArray(JDouble)(8)
doubleArray0[2] = (-3222.294379211836)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.negate()
brentSolver0 = BrentSolver(polynomialFunction1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_solve(brentSolver0, JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), Double.POSITIVE_INFINITY, 6.002061458699101E-6)
__record_result__('test14532', 'FAILING', result)

# Test 5767
# --- translated method: test5767 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[1] = 259.08838858
doubleArray0[2] = (-3272.01793746763)
doubleArray0[3] = 441.439546525061
doubleArray0[4] = (-3272.01793746763)
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver(polynomialFunction0)
brentSolver1 = BrentSolver(univariateRealFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_solve(brentSolver1, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3272.01793746763), 441.439546525061, (-1464.75729))
__record_result__('test5767', 'FAILING', result)

# Test 3320
# --- translated method: test3320 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[1] = 259.08838858
doubleArray0[2] = (-3272.01793746763)
doubleArray0[3] = 441.439546525061
doubleArray0[4] = 259.08838858
doubleArray0[5] = 0.0
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver(polynomialFunction0)
brentSolver1 = BrentSolver(univariateRealFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_solve(brentSolver1, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3272.01793746763), 441.439546525061, (-1464.75729))
__record_result__('test3320', 'FAILING', result)

# Test 16360
# --- translated method: test16360 ---
doubleArray0 = JArray(JDouble)(5)
doubleArray0[2] = 441.439546525061
doubleArray1 = JArray(JDouble)(5)
doubleArray1[0] = 2.8615869650155006E-6
doubleArray1[1] = 0.0
doubleArray1[2] = 2.0000028615951537
doubleArray1[3] = (-4.501565305353689E-12)
doubleArray1[4] = (-1.0)
polynomialFunction0 = PolynomialFunction(doubleArray1)
brentSolver0 = BrentSolver(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_solve(brentSolver0, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1207.356729474844), 441.439546525061, (-767.289845208541))
__record_result__('test16360', 'FAILING', result)

# Test 4050
# --- translated method: test4050 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_solve(brentSolver0, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-14, 441.439546525061, 2.0)
__record_result__('test4050', 'FAILING', result)

# Test 29560
# --- translated method: test29560 ---
doubleArray0 = JArray(JDouble)(3)
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction1.subtract(polynomialFunction0)
polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction2)
double0 = brentSolver0.solve(JObject(polynomialFunction3, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0, 441.439546525061, 8.82879093050122E-4)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_solve(brentSolver0, JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3115.246896380987), Double.POSITIVE_INFINITY, 718.83229994087)
__record_result__('test29560', 'FAILING', result)

# Test 26761
# --- translated method: test26761 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_solve(brentSolver0, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 5.83449805216081E-6, 828.311095723, 441.439546525061)
__record_result__('test26761', 'FAILING', result)

# Test 6879
# --- translated method: test6879 ---
doubleArray0 = JArray(JDouble)(3)
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = JObject(polynomialFunction0.derivative(), JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))
brentSolver0 = BrentSolver(polynomialFunction1)
polynomialFunction2 = JObject(polynomialFunction1.derivative(), JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_solve(brentSolver0, JObject(polynomialFunction2, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-185.25538894467), 3004.13019185, 2350.677747684)
__record_result__('test6879', 'FAILING', result)

# Test 24284
# --- translated method: test24284 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction0.multiply(polynomialFunction1)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction3 = PolynomialFunction(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_solve(brentSolver0, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 3.2604061263278154E-6, 441.439546525061, 1.304164668392005E-5)
__record_result__('test24284', 'FAILING', result)

# Test 23085
# --- translated method: test23085 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_solve(brentSolver0, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 3.2604061263278154E-6, 441.439546525061, 1.304164668392005E-5)
__record_result__('test23085', 'FAILING', result)

# Test 11635
# --- translated method: test11635 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[0] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
doubleArray1 = JArray(JDouble)(6)
doubleArray1[0] = (-1.8658300300107136E-12)
doubleArray1[1] = JDouble((-964))
doubleArray1[2] = (-13.582314027277373)
doubleArray1[3] = JDouble((-964))
doubleArray1[4] = (-2680.0)
doubleArray1[5] = (-1.8658300300107136E-12)
polynomialFunction1 = PolynomialFunction(doubleArray1)
brentSolver0 = BrentSolver(polynomialFunction1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_solve(brentSolver0, JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1011.7121462), 959.392438, (-864.0))
__record_result__('test11635', 'FAILING', result)

# Test 5371
# --- translated method: test5371 ---
doubleArray0 = JArray(JDouble)(20)
doubleArray0[0] = 2974.45
doubleArray0[1] = 2974.45
doubleArray0[2] = (-1.0)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver()
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction1.subtract(polynomialFunction0)
polynomialFunction3 = polynomialFunction1.multiply(polynomialFunction0)
polynomialFunction4 = polynomialFunction1.polynomialDerivative()
polynomialFunction5 = PolynomialFunction(doubleArray0)
polynomialFunction6 = polynomialFunction5.add(polynomialFunction2)
brentSolver1 = BrentSolver(polynomialFunction6)
double1 = brentSolver1.solve((-1.0), 2974.45)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_solve(brentSolver0, JObject(polynomialFunction5, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0, 2974.45, 1932.77786)
__record_result__('test5371', 'FAILING', result)

# Test 38437
# --- translated method: test38437 ---
doubleArray0 = JArray(JDouble)(10)
doubleArray0[2] = (-884.9468661622998)
doubleArray0[3] = 4197.45382211
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = JObject(polynomialFunction0.derivative(), JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))
brentSolver0 = BrentSolver(polynomialFunction1)
polynomialFunction2 = polynomialFunction0.negate()
polynomialFunction3 = polynomialFunction2.polynomialDerivative()
polynomialFunction4 = polynomialFunction0.polynomialDerivative()
polynomialFunction5 = polynomialFunction1.subtract(polynomialFunction2)
brentSolver1 = BrentSolver()
brentSolver1.setFunctionValueAccuracy(0.5013385575471823)
double0 = brentSolver0.solve(1.0E-6, 4197.45382211, 0.5013385575471823)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_solve(brentSolver1, JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1912.36130128, 4197.45382211, 2013.1826934447656)
__record_result__('test38437', 'FAILING', result)

# Test 15640
# --- translated method: test15640 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArray(JDouble)(7)
doubleArray0[1] = 1.0E-15
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = JObject(polynomialFunction0.derivative(), JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))
set_solver_result(brentSolver0, 1.0E-15, 46.4527446, 135)
polynomialFunction2 = polynomialFunction1.add(polynomialFunction0)
polynomialFunction3 = polynomialFunction0.negate()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_solve(brentSolver0, JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-15, JDouble(135), 2.000015500000002)
__record_result__('test15640', 'FAILING', result)

# Test 15166
# --- translated method: test15166 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArray(JDouble)(7)
doubleArray0[1] = 1.0E-15
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = JObject(polynomialFunction0.derivative(), JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))
set_solver_result(brentSolver0, 1.0E-15, 46.4527446, 135)
polynomialFunction2 = polynomialFunction1.add(polynomialFunction0)
polynomialFunction3 = polynomialFunction1.multiply(polynomialFunction2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_solve(brentSolver0, JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-15, JDouble(135), 2.000015500000002)
__record_result__('test15166', 'FAILING', result)

# Test 13827
# --- translated method: test13827 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArray(JDouble)(7)
doubleArray0[1] = 1.0E-15
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = JObject(polynomialFunction0.derivative(), JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))
set_solver_result(brentSolver0, 1.0E-15, 46.4527446, 135)
polynomialFunction2 = polynomialFunction1.add(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_solve(brentSolver0, JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-15, JDouble(135), 2.000015500000002)
__record_result__('test13827', 'FAILING', result)

# Test 15457
# --- translated method: test15457 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArray(JDouble)(7)
doubleArray0[0] = 46.4527446
doubleArray0[3] = 1.1967944091780952E-17
doubleArray0[6] = (-1.0)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver1 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.add(polynomialFunction0)
brentSolver1.setRelativeAccuracy(1.1967944091780952E-17)
polynomialFunction2 = polynomialFunction0.subtract(polynomialFunction0)
double0 = brentSolver1.solve(1.5, 2.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_solve(brentSolver0, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-6.1673846246797138E18), 2.0, (-1354.2021707497))
__record_result__('test15457', 'FAILING', result)

# Test 15315
# --- translated method: test15315 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArray(JDouble)(7)
doubleArray0[1] = 1.0E-15
polynomialFunction0 = PolynomialFunction(doubleArray0)
#brentSolver0.setResult(1.0E-15, 46.4527446, 135)
set_solver_result(brentSolver0, 1.0E-15, 46.4527446, 135)
polynomialFunction1 = polynomialFunction0.add(polynomialFunction0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
result = oracle_solve(brentSolver0, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-15, JDouble(135), 2.000015500000002)
__record_result__('test15315', 'FAILING', result)
