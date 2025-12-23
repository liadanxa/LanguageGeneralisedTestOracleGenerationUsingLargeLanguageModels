import os, glob, jpype, jpype.imports

# --------- JVM + CLASSPATH SETUP ----------
BUNDLE = r"Defects4J\Math-73b-bundle"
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


__record_result__('testunknown', 'PASSING', '__no_mut_call_found__')

# Test 15421
# --- translated method: test15421 ---
doubleArray0 = JArray(JDouble)(8)
doubleArray0[2] = (-3222.294379211836)
double0 = Double.POSITIVE_INFINITY
doubleArray0[3] = Double.POSITIVE_INFINITY
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction1.multiply(polynomialFunction0)
brentSolver1 = BrentSolver(polynomialFunction0)
polynomialFunction3 = PolynomialFunction(doubleArray0)
polynomialFunction4 = polynomialFunction0.negate()
brentSolver2 = BrentSolver(polynomialFunction4)
result = oracle_solve(brentSolver0, JObject(polynomialFunction2, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), Double.POSITIVE_INFINITY, 1.0E-15)
__record_result__('test15421', 'PASSING', result)

# Test 4411
# --- translated method: test4411 ---
doubleArray0 = JArray(JDouble)(6)
double0 = 441.439546525061
doubleArray0[2] = 441.439546525061
doubleArray0[4] = 0.0
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver()
brentSolver1 = BrentSolver(univariateRealFunction0)
result = oracle_solve(brentSolver1, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3272.01793746763), 0.0, (-1525.306))
__record_result__('test4411', 'PASSING', result)

# Test 3115
# --- translated method: test3115 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[1] = 259.08838858
doubleArray0[2] = 259.08838858
doubleArray0[3] = 441.439546525061
doubleArray0[4] = 259.08838858
doubleArray0[5] = (-1525.306)
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver(polynomialFunction0)
brentSolver1 = BrentSolver(univariateRealFunction0)
brentSolver1.setAbsoluteAccuracy(441.439546525061)
result = oracle_solve(brentSolver1, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3272.01793746763), 441.439546525061, (-1464.75729))
__record_result__('test3115', 'PASSING', result)

# Test 2219
# --- translated method: test2219 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[1] = 259.08838858
doubleArray0[2] = (-3272.01793746763)
doubleArray0[3] = 441.439546525061
doubleArray0[4] = 0.0
doubleArray0[5] = (-1525.306)
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver(polynomialFunction0)
brentSolver1 = BrentSolver(univariateRealFunction0)
result = oracle_solve(brentSolver1, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3272.01793746763), 441.439546525061, (-1525.306))
__record_result__('test2219', 'PASSING', result)

# Test 2116
# --- translated method: test2116 ---
doubleArray0 = JArray(JDouble)(6)
doubleArray0[1] = 259.08838858
doubleArray0[2] = (-3272.01793746763)
doubleArray0[3] = 441.439546525061
doubleArray0[4] = 0.0
doubleArray0[5] = (-1525.306)
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver(polynomialFunction0)
brentSolver1 = BrentSolver(univariateRealFunction0)
result = oracle_solve(brentSolver1, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3272.01793746763), 441.439546525061, (-1464.75729))
__record_result__('test2116', 'PASSING', result)

# Test 6204
# --- translated method: test6204 ---
doubleArray0 = JArray(JDouble)(3)
doubleArray0[1] = 2974.45
doubleArray0[2] = (-1.0)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver()
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction1.subtract(polynomialFunction0)
polynomialFunction3 = polynomialFunction1.polynomialDerivative()
polynomialFunction4 = PolynomialFunction(doubleArray0)
polynomialFunction5 = polynomialFunction4.add(polynomialFunction2)
brentSolver1 = BrentSolver(polynomialFunction5)
double0 = brentSolver1.solve(1.5, Double.POSITIVE_INFINITY, 2974.45)
double1 = brentSolver1.solve((-1.0), 2974.45)
double2 = (-783.6)
result = oracle_solve(brentSolver1, JObject(polynomialFunction5, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.5, 2974.45, 1401.7774482978527)
__record_result__('test6204', 'PASSING', result)

# Test 1354
# --- translated method: test1354 ---
doubleArray0 = JArray(JDouble)(9)
doubleArray0[0] = (-703.6921231213)
double0 = Double.NaN
doubleArray0[1] = (-703.6921231213)
doubleArray0[2] = 1308.44
doubleArray0[3] = (-5344.40202834)
doubleArray0[4] = 363.11740906019
doubleArray0[5] = 77.404
doubleArray0[6] = 542.0
doubleArray0[7] = 0.0
doubleArray0[8] = 0.0
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(2)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunctionArray0[0] = polynomialFunction0
polynomialFunction1 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction1.derivative()
polynomialFunctionArray0[1] = polynomialFunction1
brentSolver0 = BrentSolver(polynomialFunction1)
result = oracle_solve(brentSolver0, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-703.6921231213), 363.11740906019, 0.0)
__record_result__('test1354', 'PASSING', result)