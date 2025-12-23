# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_50\FailingTests.java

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
from org.apache.commons.math.analysis import UnivariateRealFunction
from org.apache.commons.math.analysis.function import Abs
from org.apache.commons.math.analysis.function import Acos
from org.apache.commons.math.analysis.function import Acosh
from org.apache.commons.math.analysis.function import Asin
from org.apache.commons.math.analysis.function import Asinh
from org.apache.commons.math.analysis.function import Atan
from org.apache.commons.math.analysis.function import Atanh
from org.apache.commons.math.analysis.function import Cbrt
from org.apache.commons.math.analysis.function import Ceil
from org.apache.commons.math.analysis.function import Constant
from org.apache.commons.math.analysis.function import Cos
from org.apache.commons.math.analysis.function import Cosh
from org.apache.commons.math.analysis.function import Exp
from org.apache.commons.math.analysis.function import Expm1
from org.apache.commons.math.analysis.function import Floor
from org.apache.commons.math.analysis.function import Gaussian
from org.apache.commons.math.analysis.function import HarmonicOscillator
from org.apache.commons.math.analysis.function import Identity
from org.apache.commons.math.analysis.function import Inverse
from org.apache.commons.math.analysis.function import Log
from org.apache.commons.math.analysis.function import Log10
from org.apache.commons.math.analysis.function import Log1p
from org.apache.commons.math.analysis.function import Logistic
from org.apache.commons.math.analysis.function import Logit
from org.apache.commons.math.analysis.function import Minus
from org.apache.commons.math.analysis.function import Power
from org.apache.commons.math.analysis.function import Rint
from org.apache.commons.math.analysis.function import Sigmoid
from org.apache.commons.math.analysis.function import Signum
from org.apache.commons.math.analysis.function import Sin
from org.apache.commons.math.analysis.function import Sinc
from org.apache.commons.math.analysis.function import Sinh
from org.apache.commons.math.analysis.function import Sqrt
from org.apache.commons.math.analysis.function import Tan
from org.apache.commons.math.analysis.function import Tanh
from org.apache.commons.math.analysis.function import Ulp
from org.apache.commons.math.analysis.polynomials import PolynomialFunction
from org.apache.commons.math.analysis.polynomials import PolynomialFunctionLagrangeForm
from org.apache.commons.math.analysis.solvers import AllowedSolution
from org.apache.commons.math.analysis.solvers import BaseSecantSolver
from org.apache.commons.math.analysis.solvers import IllinoisSolver
from org.apache.commons.math.analysis.solvers import PegasusSolver
from org.apache.commons.math.analysis.solvers import RegulaFalsiSolver
from org.jfree.data.time import Day
from org.jfree.data.time import FixedMillisecond
from org.jfree.data.time import Hour
from org.jfree.data.time import Millisecond
from org.jfree.data.time import Minute
from org.jfree.data.time import Month
from org.jfree.data.time import Second
from org.jfree.data.time import SerialDate
from org.jfree.data.time import SimpleTimePeriod
from org.jfree.data.time import SpreadsheetDate
from org.jfree.data.time import TimeSeries
from org.jfree.data.time import TimeSeriesDataItem
from org.jfree.data.time import Week
from org.jfree.data.time import Year
from org.jfree.data.xy import CategoryTableXYDataset
from org.jfree.data.xy import DefaultTableXYDataset
from org.jfree.data.xy import DefaultXYDataset
from org.jfree.data.xy import OHLCDataItem
from org.jfree.data.xy import XYDataItem
from org.jfree.data.xy import XYDatasetTableModel
from org.jfree.data.xy import XYSeries
from org.junit import After
from org.junit import Before
from org.junit import Test
from org.junit.runner import RunWith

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

# Test 10262
# --- translated method: test10262 ---
int0 = 1807
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = JDouble(1807)
doubleArray0[2] = JDouble(1807)
doubleArray0[3] = (-190.539313)
doubleArray0[4] = JDouble(1807)
doubleArray0[5] = 1.0
doubleArray0[6] = (-190.539313)
regulaFalsiSolver0 = RegulaFalsiSolver()
sigmoid0 = Sigmoid(1.0, (-190.539313))
univariateRealFunction0 = sigmoid0.derivative()
double0 = regulaFalsiSolver0.solve(1807, JObject(sigmoid0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-190.539313), 1807.0, 1.0)
regulaFalsiSolver1 = RegulaFalsiSolver()
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [1, -5.25]
regulaFalsiSolver1.solve(1807, univariateRealFunction0, 1.0, (-5.24985854072999), 1720.61)

# Test 10515
# --- translated method: test10515 ---
illinoisSolver0 = IllinoisSolver((-190.539313), (-190.539313))
signum0 = Signum()
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = JDouble(1807)
doubleArray0[1] = JDouble(1807)
doubleArray0[2] = JDouble(1807)
doubleArray0[3] = (-190.539313)
doubleArray0[4] = JDouble(1807)
doubleArray0[3] = 4.794202067457856
doubleArray0[6] = (-190.539313)
doubleArray0[0] = (-190.539313)
polynomialFunction0 = PolynomialFunction(doubleArray0)
regulaFalsiSolver0 = RegulaFalsiSolver()
polynomialFunction1 = PolynomialFunction(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(698, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-190.539313), (-1.0), 1550.423349254209)

# Test 10338
# --- translated method: test10338 ---
illinoisSolver0 = IllinoisSolver((-190.539313), (-190.539313))
signum0 = Signum()
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = JDouble(1807)
doubleArray0[1] = JDouble(1807)
doubleArray0[2] = JDouble(1807)
doubleArray0[4] = JDouble(1807)
doubleArray0[5] = 4.794202067457856
doubleArray0[6] = (-190.539313)
doubleArray0[0] = (-190.539313)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction0.subtract(polynomialFunction1)
regulaFalsiSolver0 = RegulaFalsiSolver()
polynomialFunction3 = PolynomialFunction(doubleArray0)
int0 = regulaFalsiSolver0.getMaxEvaluations()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(698, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-190.539313), (-1.0), 1550.423349254209)

# Test 9915
# --- translated method: test9915 ---
illinoisSolver0 = IllinoisSolver((-190.539313), (-190.539313))
signum0 = Signum()
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = JDouble(1807)
doubleArray0[1] = JDouble(1807)
doubleArray0[2] = JDouble(1807)
doubleArray0[3] = (-190.539313)
doubleArray0[4] = JDouble(1807)
doubleArray0[5] = 4.794202067457856
doubleArray0[6] = (-190.539313)
doubleArray0[0] = (-190.539313)
polynomialFunction0 = PolynomialFunction(doubleArray0)
regulaFalsiSolver0 = RegulaFalsiSolver()
polynomialFunction1 = PolynomialFunction(doubleArray0)
double0 = regulaFalsiSolver0.solve(1722, JObject(signum0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-190.539313), 1807.0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(698, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-190.539313), (-1.0), 1550.423349254209)

# Test 10701
# --- translated method: test10701 ---
illinoisSolver0 = IllinoisSolver((-190.539313), (-190.539313))
signum0 = Signum()
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = JDouble(1807)
doubleArray0[1] = JDouble(1807)
doubleArray0[2] = JDouble(1807)
doubleArray0[4] = JDouble(1807)
doubleArray0[5] = 1.0
regulaFalsiSolver0 = RegulaFalsiSolver()
sigmoid0 = Sigmoid(1.0, 0.0)
univariateRealFunction0 = sigmoid0.derivative()
double0 = regulaFalsiSolver0.solve(1807, JObject(sigmoid0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0, 1807.0, 1.0)
allowedSolution0 = AllowedSolution.LEFT_SIDE
int0 = (-1442)
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (-1,442) exceeded: evaluations
regulaFalsiSolver0.solve((-1442), JObject(signum0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble(1807), JDouble(1807), 0.0, allowedSolution0)

# Test 7468
# --- translated method: test7468 ---
illinoisSolver0 = IllinoisSolver(1.0471975511965979, 0.75)
signum0 = Signum()
allowedSolution0 = AllowedSolution.ANY_SIDE
double0 = illinoisSolver0.solve_original(598, signum0, (-1.0), 598, 0.04168701738764507, allowedSolution0)
regulaFalsiSolver0 = RegulaFalsiSolver()
sigmoid0 = Sigmoid(1.0471975511965979, 168.7480064465)
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (0) exceeded: evaluations
regulaFalsiSolver0.solve(0, JObject(sigmoid0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 168.7480064465, 243.35646433333335, 1.2246467991473532E-16)

# Test 10776
# --- translated method: test10776 ---
illinoisSolver0 = IllinoisSolver((-166.58712519371824), (-166.58712519371824))
signum0 = Signum()
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = JDouble(1807)
doubleArray0[1] = JDouble(1807)
doubleArray0[2] = JDouble(1807)
doubleArray0[3] = (-166.58712519371824)
doubleArray0[4] = JDouble(1807)
doubleArray0[5] = 1.0
doubleArray0[6] = (-166.58712519371824)
regulaFalsiSolver0 = RegulaFalsiSolver()
sigmoid0 = Sigmoid(1.0, (-166.58712519371824))
univariateRealFunction0 = sigmoid0.derivative()
double0 = regulaFalsiSolver0.solve(1807, JObject(sigmoid0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-166.58712519371824), 1807.0, 1.0)
regulaFalsiSolver1 = RegulaFalsiSolver()
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (-1,442) exceeded: evaluations
regulaFalsiSolver0.solve((-1442), JObject(sigmoid0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 5539.548, 1807.0, 5539.548)

# Test 11146
# --- translated method: test11146 ---
illinoisSolver0 = IllinoisSolver((-190.539313))
signum0 = Signum()
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = JDouble(1807)
doubleArray0[1] = JDouble(1807)
doubleArray0[2] = JDouble(1807)
doubleArray0[3] = (-190.539313)
doubleArray0[4] = JDouble(1807)
doubleArray0[6] = (-190.539313)
regulaFalsiSolver0 = RegulaFalsiSolver()
sigmoid0 = Sigmoid(1.0, (-190.539313))
double0 = regulaFalsiSolver0.solve(1807, JObject(sigmoid0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-190.539313), 1807.0, 0.0)
regulaFalsiSolver1 = RegulaFalsiSolver()
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (-1,442) exceeded: evaluations
regulaFalsiSolver1.solve((-1442), JObject(signum0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1807.0, 1.9571165104035172E-9, 1.9571165104035172E-9)

# Test 7942
# --- translated method: test7942 ---
asinh0 = Asinh()
regulaFalsiSolver0 = RegulaFalsiSolver((-33))
regulaFalsiSolver1 = RegulaFalsiSolver()
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (-33) exceeded: evaluations
regulaFalsiSolver1.solve((-33), JObject(asinh0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble(4342), 874.094023872883, JDouble((-33)))

# Test 6884
# --- translated method: test6884 ---
illinoisSolver0 = IllinoisSolver((-190.539313), (-190.539313))
signum0 = Signum()
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[1] = JDouble(1807)
doubleArray0[2] = JDouble(1807)
doubleArray0[3] = (-190.539313)
doubleArray0[4] = JDouble(1807)
doubleArray0[5] = 1.0
doubleArray0[6] = (-190.539313)
doubleArray0[0] = (-190.539313)
polynomialFunction0 = PolynomialFunction(doubleArray0)
regulaFalsiSolver0 = RegulaFalsiSolver()
polynomialFunction1 = PolynomialFunction(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(698, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-190.539313), (-1.0), 1550.423349254209)

# Test 7112
# --- translated method: test7112 ---
illinoisSolver0 = IllinoisSolver((-190.539313), (-190.539313))
signum0 = Signum()
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = JDouble(1807)
doubleArray0[1] = JDouble(1807)
doubleArray0[2] = JDouble(1807)
doubleArray0[3] = (-190.539313)
doubleArray0[4] = JDouble(1807)
doubleArray0[6] = (-190.539313)
regulaFalsiSolver0 = RegulaFalsiSolver()
sigmoid0 = Sigmoid(1.0, (-190.539313))
double0 = regulaFalsiSolver0.solve(1807, JObject(sigmoid0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-190.539313), 1807.0, 0.0)
regulaFalsiSolver1 = RegulaFalsiSolver()
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (-1,442) exceeded: evaluations
regulaFalsiSolver1.solve((-1442), JObject(signum0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1807.0, 1.9571165104035172E-9, 1.9571165104035172E-9)

# Test 9498
# --- translated method: test9498 ---
illinoisSolver0 = IllinoisSolver(1688.1721, 1688.1721)
signum0 = Signum()
double0 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY
illinoisSolver0.setup(441, signum0, 1.0E-6, 692.31353, 415.3920453519788)
double1 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY
pegasusSolver0 = PegasusSolver(441, (-1829.0), 1.0)
allowedSolution0 = AllowedSolution.RIGHT_SIDE
double2 = pegasusSolver0.solve(4487512, JObject(signum0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1829.0), JDouble(4487512), 1.0E-6, allowedSolution0)
regulaFalsiSolver0 = RegulaFalsiSolver()
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [2,242,841.5, 2,608.506]
regulaFalsiSolver0.solve(441, JObject(signum0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 2242841.5, 2608.506, 1.0E-6)

# Test 8320
# --- translated method: test8320 ---
illinoisSolver0 = IllinoisSolver((-166.58712519371824), (-166.58712519371824))
signum0 = Signum()
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = JDouble(1807)
doubleArray0[1] = JDouble(1807)
doubleArray0[2] = JDouble(1807)
doubleArray0[3] = (-166.58712519371824)
doubleArray0[4] = JDouble(1807)
doubleArray0[5] = 1.0
doubleArray0[6] = (-166.58712519371824)
regulaFalsiSolver0 = RegulaFalsiSolver()
sigmoid0 = Sigmoid(1.0, (-166.58712519371824))
univariateRealFunction0 = sigmoid0.derivative()
double0 = regulaFalsiSolver0.solve(1807, JObject(sigmoid0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-166.58712519371824), 1807.0, 1.0)
double1 = (-1.0)
allowedSolution0 = AllowedSolution.LEFT_SIDE
int0 = (-1442)
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (-1,442) exceeded: evaluations
regulaFalsiSolver0.solve((-1442), JObject(signum0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble(1807), JDouble(1807), (-1.0), allowedSolution0)

# Test 7914
# --- translated method: test7914 ---
illinoisSolver0 = IllinoisSolver(1688.1721, 1688.1721)
signum0 = Signum()
double0 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY
double1 = illinoisSolver0.solve(441, JObject(signum0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-561.0), 692.31353, 692.31353)
regulaFalsiSolver0 = RegulaFalsiSolver(1.0E-6, 441, 441)
allowedSolution0 = AllowedSolution.BELOW_SIDE
regulaFalsiSolver0.setup((-493), signum0, 1.0E-6, (-493), 1.0E-6)
double2 = regulaFalsiSolver0.solve(441, JObject(signum0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-561.0), 1688.1721, 1688.1721, allowedSolution0)
int0 = 5670062
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [1,688.172, 1,688.172]
regulaFalsiSolver0.solve(1698758287, JObject(signum0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1688.1721, 1688.1721, 1.8928708271816403, allowedSolution0)

# Test 6747
# --- translated method: test6747 ---
illinoisSolver0 = IllinoisSolver(1688.1721, 1688.1721)
signum0 = Signum()
double0 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY
double1 = illinoisSolver0.solve(441, JObject(signum0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-561.0), 692.31353, 692.31353)
regulaFalsiSolver0 = RegulaFalsiSolver(1.0E-6, 441, 441)
allowedSolution0 = AllowedSolution.BELOW_SIDE
regulaFalsiSolver0.setup((-493), signum0, 1.0E-6, (-493), 1.0E-6)
double2 = regulaFalsiSolver0.solve(441, JObject(signum0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-561.0), 259.3945, 259.3945, allowedSolution0)
int0 = 5670062
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [1,688.172, 1,688.172]
regulaFalsiSolver0.solve(1698758287, JObject(signum0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1688.1721, 1688.1721, 1.8928708271816403, allowedSolution0)

# Test 6413
# --- translated method: test6413 ---
illinoisSolver0 = IllinoisSolver((-190.539313), (-190.539313))
signum0 = Signum()
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = JDouble(1807)
doubleArray0[1] = JDouble(1807)
doubleArray0[2] = JDouble(1807)
doubleArray0[3] = (-190.539313)
doubleArray0[4] = JDouble(1807)
doubleArray0[5] = 1.0
doubleArray0[6] = (-190.539313)
doubleArray0[0] = (-190.539313)
polynomialFunction0 = PolynomialFunction(doubleArray0)
regulaFalsiSolver0 = RegulaFalsiSolver()
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction0.polynomialDerivative()
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [1,807, 822.305]
regulaFalsiSolver0.solve(698, JObject(polynomialFunction2, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble(1807), 822.304594, (-190.539313))

# Test 5120
# --- translated method: test5120 ---
illinoisSolver0 = IllinoisSolver((-190.539313), (-190.539313))
signum0 = Signum()
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = JDouble(1807)
doubleArray0[1] = JDouble(1807)
doubleArray0[2] = JDouble(1807)
doubleArray0[3] = (-190.539313)
doubleArray0[4] = JDouble(1807)
doubleArray0[5] = 1.0
doubleArray0[6] = (-190.539313)
regulaFalsiSolver0 = RegulaFalsiSolver()
sigmoid0 = Sigmoid(1.0, (-190.539313))
double0 = regulaFalsiSolver0.solve(1807, JObject(sigmoid0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-190.539313), 1807.0, 1.0)
double1 = (-1.0)
allowedSolution0 = AllowedSolution.LEFT_SIDE
int0 = (-1442)
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (-1,442) exceeded: evaluations
regulaFalsiSolver0.solve((-1442), JObject(signum0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble(1807), JDouble(1807), (-1.0), allowedSolution0)

# Test 4051
# --- translated method: test4051 ---
illinoisSolver0 = IllinoisSolver(1688.1721, 1688.1721)
signum0 = Signum()
double0 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY
double1 = illinoisSolver0.solve(441, JObject(signum0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-561.0), 692.31353, 692.31353)
regulaFalsiSolver0 = RegulaFalsiSolver(1.0E-6, 441, 441)
allowedSolution0 = AllowedSolution.ABOVE_SIDE
double2 = regulaFalsiSolver0.solve(441, JObject(signum0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-561.0), 259.3945, 259.3945, allowedSolution0)
double3 = illinoisSolver0.doSolve()
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [259.394, 0]
regulaFalsiSolver0.solve(5670062, JObject(signum0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 259.3945, 2.324997920421084E-6, 1461.6718357)

# Test 3754
# --- translated method: test3754 ---
cbrt0 = Cbrt()
regulaFalsiSolver0 = RegulaFalsiSolver()
double0 = regulaFalsiSolver0.solve(495, JObject(cbrt0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 3306.221636532, 0.0, 3617.2)
sqrt0 = Sqrt()
int0 = regulaFalsiSolver0.getEvaluations()
regulaFalsiSolver0.incrementEvaluationCount()
int1 = regulaFalsiSolver0.getMaxEvaluations()
allowedSolution0 = AllowedSolution.ANY_SIDE
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (-429,496,730) exceeded: evaluations
regulaFalsiSolver0.solve((-429496730), JObject(sqrt0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 3306.221636532, 358.533283, allowedSolution0)

# Test 3562
# --- translated method: test3562 ---
illinoisSolver0 = IllinoisSolver()
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = (-1185.3166643)
doubleArray0[1] = (-3187.902700427)
doubleArray0[2] = (-1.7168146928204135)
doubleArray0[3] = 0.5
polynomialFunction0 = PolynomialFunction(doubleArray0)
regulaFalsiSolver0 = RegulaFalsiSolver(0.5, (-1185.3166643), (-1.7168146928204135))
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values()
pegasusSolver0 = PegasusSolver((-0.16624882440418567), (-1010.0), 0.5)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction0.subtract(polynomialFunction1)
# Undeclared exception: org.apache.commons.math.exception.NoBracketingException
# function values at endpoints do not have different signs, endpoints: [-3,187.903, -3,013.855], values: [-16,206,173,022.656, -13,693,892,471.556]
regulaFalsiSolver0.solve(410, JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3187.902700427), (-3013.8547893), 1.0)

# Test 3088
# --- translated method: test3088 ---
cbrt0 = Cbrt()
regulaFalsiSolver0 = RegulaFalsiSolver()
double0 = regulaFalsiSolver0.solve(495, JObject(cbrt0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 3306.221636532, 0.0, 3617.2)
int0 = regulaFalsiSolver0.getEvaluations()
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = JDouble((-429496730))
doubleArray0[1] = 0.0
doubleArray0[2] = 0.0
doubleArray0[3] = JDouble(495)
doubleArray0[4] = 3306.221636532
doubleArray0[5] = 0.0
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.multiply(polynomialFunction0)
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [495, 0]
regulaFalsiSolver0.solve(495, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble(495), 8.430154663819131E-5, 9.5855188636432E-4)

# Test 2116
# --- translated method: test2116 ---
illinoisSolver0 = IllinoisSolver((-190.539313), (-190.539313))
signum0 = Signum()
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = JDouble(1807)
doubleArray0[1] = JDouble(1807)
doubleArray0[2] = JDouble(1807)
doubleArray0[3] = (-190.539313)
doubleArray0[4] = JDouble(1807)
doubleArray0[5] = 1.0
doubleArray0[6] = (-190.539313)
doubleArray0[0] = (-190.539313)
polynomialFunction0 = PolynomialFunction(doubleArray0)
regulaFalsiSolver0 = RegulaFalsiSolver()
polynomialFunction1 = PolynomialFunction(doubleArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(698, JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-190.539313), (-1.0), 1550.423349254209)

# Test 30
# --- translated method: test30 ---
double0 = 0.0
pegasusSolver0 = PegasusSolver(0.0, 0.0, 0.0)
int0 = 2389
int1 = 13
cos0 = Cos()
# Undeclared exception: org.apache.commons.math.exception.NoBracketingException
# function values at endpoints do not have different signs, endpoints: [-307.56, 13], values: [0.95, 0.907]
pegasusSolver0.solve(13, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-307.56), JDouble(13))

# Test 14
# --- translated method: test14 ---
regulaFalsiSolver0 = RegulaFalsiSolver(1819.6, 1819.6, 1819.6)
allowedSolution0 = AllowedSolution.LEFT_SIDE
# Undeclared exception: org.apache.commons.math.exception.NullArgumentException
# null is not allowed
regulaFalsiSolver0.solve((-1564), JObject(None, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1819.6, 0.0, 0.0, allowedSolution0)

# Test 8
# --- translated method: test8 ---
pegasusSolver0 = PegasusSolver(1688.1721, 1688.1721)
int0 = 0
asinh0 = Asinh()
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (0) exceeded: evaluations
pegasusSolver0.solve(0, JObject(asinh0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble(0), 2028.30772637, 1.0)

# Test 2475
# --- translated method: test2475 ---
illinoisSolver0 = IllinoisSolver()
asinh0 = Asinh()
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [2, 2]
illinoisSolver0.solve(2, JObject(asinh0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble(2), JDouble(2), JDouble(2))

# Test 4689
# --- translated method: test4689 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
atan0 = Atan()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
double0 = (-3958.4085483207164)
double1 = regulaFalsiSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3958.4085483207164), 1.0E-6, allowedSolution0)
double2 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY
regulaFalsiSolver1 = RegulaFalsiSolver()
ulp0 = Ulp()
logit0 = Logit((-3958.4085483207164), 8388607)
allowedSolution1 = AllowedSolution.RIGHT_SIDE
int0 = 404350951
double3 = regulaFalsiSolver0.solve(404350951, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-171.4), JDouble(404350951), allowedSolution1)
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values()
allowedSolution2 = AllowedSolution.RIGHT_SIDE
double4 = 3897.010460959
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [2,475.773, -2,261]
regulaFalsiSolver1.solve(8388607, JObject(logit0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 2475.77259853, (-2261.0), 3897.010460959, allowedSolution2)

# Test 4451
# --- translated method: test4451 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
atan0 = Atan()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
double0 = regulaFalsiSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3958.4085483207164), 1.0E-6, allowedSolution0)
int0 = (-1517)
double1 = regulaFalsiSolver0.computeObjectiveValue((-1517))
double2 = regulaFalsiSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble((-1517)), 31720.0, allowedSolution0)
double3 = regulaFalsiSolver0.computeObjectiveValue(31720.0)
regulaFalsiSolver1 = RegulaFalsiSolver()
int1 = (-2138345419)
ulp0 = Ulp()
double4 = (-0.002519404894725258)
allowedSolution1 = AllowedSolution.LEFT_SIDE
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (-1,517) exceeded: evaluations
regulaFalsiSolver1.solve((-1517), JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 7.047998871606608E-25, 1.0E-6, allowedSolution1)

# Test 3829
# --- translated method: test3829 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
atan0 = Atan()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
double0 = regulaFalsiSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3958.4085483207164), 1.0E-6, allowedSolution0)
double1 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY
regulaFalsiSolver1 = RegulaFalsiSolver()
ulp0 = Ulp()
logit0 = Logit((-3958.4085483207164), 8388607)
allowedSolution1 = AllowedSolution.RIGHT_SIDE
int0 = 404350951
double2 = regulaFalsiSolver0.solve(404350951, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-171.4), JDouble(404350951), allowedSolution1)
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values()
allowedSolution2 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [2,475.773, -2,261]
regulaFalsiSolver1.solve(8388607, JObject(logit0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 2475.77259853, (-2261.0), 3897.010460959, allowedSolution2)

# Test 3996
# --- translated method: test3996 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
int0 = 8388607
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double0 = regulaFalsiSolver0.solve(8388607, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1549.5039148, 1836.0, allowedSolution0)
atan0 = Atan()
int1 = regulaFalsiSolver0.getMaxEvaluations()
double1 = 1.0E-6
allowedSolution1 = AllowedSolution.BELOW_SIDE
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [0, -1]
regulaFalsiSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-6, (-1.0), allowedSolution1)

# Test 3884
# --- translated method: test3884 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
int0 = 8388607
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double0 = regulaFalsiSolver0.solve(8388607, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1549.5039148, 1836.0, allowedSolution0)
atan0 = Atan()
int1 = regulaFalsiSolver0.getMaxEvaluations()
allowedSolution1 = AllowedSolution.BELOW_SIDE
int2 = regulaFalsiSolver0.getMaxEvaluations()
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [0, -1]
regulaFalsiSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-6, (-1.0), allowedSolution1)

# Test 3830
# --- translated method: test3830 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
int0 = 8388607
sin0 = Sin()
double0 = 1549.5039148
double1 = 1836.0
allowedSolution0 = AllowedSolution.LEFT_SIDE
double2 = regulaFalsiSolver0.solve(8388607, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1549.5039148, 1836.0, allowedSolution0)
atan0 = Atan()
int1 = regulaFalsiSolver0.getMaxEvaluations()
double3 = 1.0E-6
allowedSolution1 = AllowedSolution.BELOW_SIDE
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [0, -1]
regulaFalsiSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-6, (-1.0), allowedSolution1)

# Test 3711
# --- translated method: test3711 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double0 = regulaFalsiSolver0.solve(8388607, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1549.5039148, 1836.0, allowedSolution0)
atan0 = Atan()
int0 = regulaFalsiSolver0.getMaxEvaluations()
double1 = 1.0E-6
allowedSolution1 = AllowedSolution.BELOW_SIDE
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [0, -1]
regulaFalsiSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-6, (-1.0), allowedSolution1)

# Test 3477
# --- translated method: test3477 ---
double0 = (-1.0)
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
int0 = 8388607
sin0 = Sin()
double1 = 1836.0
allowedSolution0 = AllowedSolution.LEFT_SIDE
double2 = regulaFalsiSolver0.solve(8388607, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1549.5039148, 1836.0, allowedSolution0)
atan0 = Atan()
int1 = regulaFalsiSolver0.getMaxEvaluations()
allowedSolution1 = AllowedSolution.BELOW_SIDE
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [0, -1]
regulaFalsiSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-6, (-1.0), allowedSolution1)

# Test 3259
# --- translated method: test3259 ---
double0 = (-1.0)
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
int0 = 8388607
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double1 = regulaFalsiSolver0.solve(8388607, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1549.5039148, 1836.0, allowedSolution0)
atan0 = Atan()
int1 = regulaFalsiSolver0.getMaxEvaluations()
allowedSolution1 = AllowedSolution.BELOW_SIDE
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [0, -1]
regulaFalsiSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-6, (-1.0), allowedSolution1)

# Test 4933
# --- translated method: test4933 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0), (-1.0))
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (288) exceeded: evaluations
regulaFalsiSolver0.solve(288, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 1836.0, allowedSolution0)

# Test 4306
# --- translated method: test4306 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
power0 = Power((-3115.28))
allowedSolution0 = AllowedSolution.ABOVE_SIDE
double0 = regulaFalsiSolver0.solve_original(1185, power0, (-3115.28), 3.298782578350142, 2836.6197232965, allowedSolution0)
rint0 = Rint()
int0 = regulaFalsiSolver0.getMaxEvaluations()
double1 = regulaFalsiSolver0.doSolve()
allowedSolution1 = AllowedSolution.ABOVE_SIDE
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [2,836.62, 1,185]
regulaFalsiSolver0.solve(1185, JObject(rint0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 2836.6197232965, JDouble(1185), allowedSolution1)

# Test 5134
# --- translated method: test5134 ---
double0 = (-1.0)
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
atan0 = Atan()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
double1 = regulaFalsiSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3958.4085483207164), 1.0E-6, allowedSolution0)
# Undeclared exception: org.apache.commons.math.exception.NoBracketingException
# function values at endpoints do not have different signs, endpoints: [0, 1,836], values: [0, 1.57]
regulaFalsiSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-6, 1836.0, allowedSolution0)

# Test 3922
# --- translated method: test3922 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(288, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 1836.0, allowedSolution0)

# Test 2638
# --- translated method: test2638 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
int0 = 8388607
atan0 = Atan()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
double0 = regulaFalsiSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3958.4085483207164), 1.0E-6, allowedSolution0)
int1 = (-1517)
double1 = regulaFalsiSolver0.computeObjectiveValue((-1517))
regulaFalsiSolver1 = RegulaFalsiSolver()
int2 = (-2138345419)
ulp0 = Ulp()
double2 = (-0.002519404894725258)
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (-2,138,345,419) exceeded: evaluations
regulaFalsiSolver1.solve((-2138345419), JObject(ulp0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-0.002519404894725258), (-62.47011), allowedSolution0)

# Test 2453
# --- translated method: test2453 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double0 = regulaFalsiSolver0.solve(8388607, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1549.5039148, 1836.0, allowedSolution0)
atan0 = Atan()
int0 = regulaFalsiSolver0.getMaxEvaluations()
allowedSolution1 = AllowedSolution.BELOW_SIDE
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [0, -1]
regulaFalsiSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-6, (-1.0), allowedSolution1)

# Test 1835
# --- translated method: test1835 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
int0 = 8388607
atan0 = Atan()
pegasusSolver0 = PegasusSolver()
allowedSolution0 = AllowedSolution.ABOVE_SIDE
double0 = pegasusSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), JDouble(8388607), allowedSolution0)
allowedSolution1 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (-933) exceeded: evaluations
regulaFalsiSolver0.solve((-933), JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), JDouble(8388607), allowedSolution1)

# Test 1295
# --- translated method: test1295 ---
double0 = (-1.0)
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
atan0 = Atan()
double1 = 0.6918073919491974
allowedSolution0 = AllowedSolution.BELOW_SIDE
double2 = regulaFalsiSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3958.4085483207164), 0.6918073919491974, allowedSolution0)
double3 = (-2013.21611441049)
allowedSolution1 = AllowedSolution.LEFT_SIDE
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (-1,517) exceeded: evaluations
regulaFalsiSolver0.solve((-1517), JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble((-1517)), (-1.8044266774742005E-18), (-2013.21611441049), allowedSolution1)

# Test 956
# --- translated method: test956 ---
double0 = (-1.0)
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
atan0 = Atan()
double1 = 1.0E-6
allowedSolution0 = AllowedSolution.BELOW_SIDE
double2 = regulaFalsiSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3958.4085483207164), 1.0E-6, allowedSolution0)
double3 = (-2013.21611441049)
allowedSolution1 = AllowedSolution.LEFT_SIDE
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (-1,517) exceeded: evaluations
regulaFalsiSolver0.solve((-1517), JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble((-1517)), 0.0, (-2013.21611441049), allowedSolution1)

# Test 621
# --- translated method: test621 ---
double0 = (-1.0)
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
atan0 = Atan()
pegasusSolver0 = PegasusSolver()
allowedSolution0 = AllowedSolution.ABOVE_SIDE
double1 = pegasusSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 953.285973820353, allowedSolution0)
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (-933) exceeded: evaluations
regulaFalsiSolver0.solve((-933), JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-4327.2), (-4327.2), allowedSolution0)

# Test 68
# --- translated method: test68 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1130.0))
int0 = 709
sigmoid0 = Sigmoid()
univariateRealFunction0 = sigmoid0.derivative()
double0 = 1132.1309
double1 = 0.0
univariateRealFunction1 = sigmoid0.derivative()
univariateRealFunction2 = sigmoid0.derivative()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
double2 = regulaFalsiSolver0.solve_original(709, univariateRealFunction0, (-1012.6213114291379), 1132.1309, 0.0, allowedSolution0)
int1 = 3879
univariateRealFunction3 = sigmoid0.derivative()
double3 = 0.5
allowedSolution1 = AllowedSolution.BELOW_SIDE
double4 = regulaFalsiSolver0.solve(3879, JObject(sigmoid0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2487.576505), (-300.297981), 0.5, allowedSolution1)
int2 = 2889
univariateRealFunction4 = sigmoid0.derivative()
allowedSolution2 = AllowedSolution.RIGHT_SIDE
double5 = regulaFalsiSolver0.solve(2889, univariateRealFunction0, 2004.855909, 0.5, allowedSolution2)
allowedSolution3 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (0) exceeded: evaluations
regulaFalsiSolver0.solve(0, univariateRealFunction1, (-2170.0173661), JDouble(0), allowedSolution3)

# Test 62
# --- translated method: test62 ---
double0 = (-1.0)
pegasusSolver0 = PegasusSolver((-1.0))
ceil0 = Ceil()
allowedSolution0 = AllowedSolution.ANY_SIDE
double1 = pegasusSolver0.solve(4, JObject(ceil0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1416.91833045226), 234.0, allowedSolution0)
ulp0 = Ulp()
allowedSolution1 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [1,380.837, -2,002.55]
pegasusSolver0.solve(4, JObject(ulp0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1380.837247, (-2002.54995588), (-1.0), allowedSolution1)

# Test 36
# --- translated method: test36 ---
illinoisSolver0 = IllinoisSolver(2.0)
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
int0 = 20
atan0 = Atan()
allowedSolution0 = AllowedSolution.BELOW_SIDE
double0 = illinoisSolver0.solve_original(20, atan0, (-756.730975311856), 2.0, (-857.918472), allowedSolution0)
sinc0 = Sinc()
boolean0 = illinoisSolver0.isSequence(0.0, 0.0, 3355.381920447)
allowedSolution1 = AllowedSolution.ABOVE_SIDE
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [0.167, 0.031]
illinoisSolver0.solve(20, JObject(sinc0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.1666666505023083, 0.031, JDouble(20), allowedSolution1)

# Test 34
# --- translated method: test34 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
int0 = 1185
double0 = (-3115.28)
power0 = Power((-3115.28))
allowedSolution0 = AllowedSolution.ANY_SIDE
double1 = regulaFalsiSolver0.solve_original(1185, power0, 182.0, 1680.8, 0.0, allowedSolution0)
int1 = (-1)
rint0 = Rint()
allowedSolution1 = AllowedSolution.RIGHT_SIDE
double2 = regulaFalsiSolver0.computeObjectiveValue(1437.1757104)
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (-1) exceeded: evaluations
regulaFalsiSolver0.solve((-1), JObject(rint0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.5, 182.0, allowedSolution1)

# Test 20
# --- translated method: test20 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
atan0 = Atan()
allowedSolution0 = AllowedSolution.BELOW_SIDE
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [0, -1]
regulaFalsiSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-6, (-1.0), allowedSolution0)

# Test 4
# --- translated method: test4 ---
pegasusSolver0 = PegasusSolver(0.0)
gaussian0 = Gaussian(0.0, 1.0E-6)
allowedSolution0 = AllowedSolution.LEFT_SIDE
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (0) exceeded: evaluations
pegasusSolver0.solve(0, JObject(gaussian0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 2.0, allowedSolution0)

# Test 13075
# --- translated method: test13075 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
int0 = regulaFalsiSolver0.getEvaluations()
int1 = 2137729965
double0 = 1.0E-6
allowedSolution0 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
regulaFalsiSolver0.solve(2137729965, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-6, 622.0328923, allowedSolution0)

# Test 12498
# --- translated method: test12498 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
int0 = regulaFalsiSolver0.getEvaluations()
int1 = regulaFalsiSolver0.getEvaluations()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
regulaFalsiSolver0.solve(2137729965, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-6, 622.0328923, allowedSolution0)

# Test 9068
# --- translated method: test9068 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
int0 = regulaFalsiSolver0.getEvaluations()
double0 = 1.0E-6
allowedSolution0 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
regulaFalsiSolver0.solve(2137729965, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-6, 622.0328923, allowedSolution0)

# Test 11811
# --- translated method: test11811 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
int0 = regulaFalsiSolver0.getEvaluations()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
regulaFalsiSolver0.solve(2137729965, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-6, 622.0328923, allowedSolution0)

# Test 8177
# --- translated method: test8177 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(288, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 1836.0, allowedSolution0)

# Test 13489
# --- translated method: test13489 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sinh0 = Sinh()
regulaFalsiSolver1 = RegulaFalsiSolver((-1763.1941913036))
int0 = 81
regulaFalsiSolver2 = RegulaFalsiSolver((-521.4), 85.0, 1.0E-6)
regulaFalsiSolver3 = RegulaFalsiSolver(1.0E-15, 1.0E-15)
double0 = (-958.75892116)
allowedSolution0 = AllowedSolution.LEFT_SIDE
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (81) exceeded: evaluations
regulaFalsiSolver3.solve(81, JObject(sinh0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-958.75892116), 0.5, allowedSolution0)

# Test 13676
# --- translated method: test13676 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sinh0 = Sinh()
regulaFalsiSolver1 = RegulaFalsiSolver((-1763.1941913036))
regulaFalsiSolver2 = RegulaFalsiSolver((-521.4), 85.0, (-1763.1941913036))
regulaFalsiSolver3 = RegulaFalsiSolver(1.0E-15, 1.0E-15)
allowedSolution0 = AllowedSolution.LEFT_SIDE
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (81) exceeded: evaluations
regulaFalsiSolver3.solve(81, JObject(sinh0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-958.75892116), 0.5, allowedSolution0)

# Test 7355
# --- translated method: test7355 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
signum0 = Signum()
allowedSolution0 = AllowedSolution.ABOVE_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(14, JObject(signum0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), JDouble(14), (-1.0), allowedSolution0)

# Test 5408
# --- translated method: test5408 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sinh0 = Sinh()
regulaFalsiSolver1 = RegulaFalsiSolver((-1764.2788534142421))
double0 = (-521.4)
regulaFalsiSolver2 = RegulaFalsiSolver(1.0E-15, 81)
allowedSolution0 = AllowedSolution.LEFT_SIDE
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (81) exceeded: evaluations
regulaFalsiSolver2.solve(81, JObject(sinh0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-958.75892116), 1.0E-15, allowedSolution0)

# Test 3481
# --- translated method: test3481 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
sin0 = Sin()
allowedSolution0 = AllowedSolution.ANY_SIDE
double0 = regulaFalsiSolver0.solve(288, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 1836.0, allowedSolution0)
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (1) exceeded: evaluations
regulaFalsiSolver0.solve(1, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble(1), (-1086.7081234), 0.11764700710773468)

# Test 15082
# --- translated method: test15082 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
sin0 = Sin()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(349, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 11.0, 1220.7122435, allowedSolution0)

# Test 16078
# --- translated method: test16078 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
sin0 = Sin()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(170, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble(170), 941.3749705188474, allowedSolution0)

# Test 18480
# --- translated method: test18480 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
illinoisSolver0 = IllinoisSolver((-1614.959), (-4157.855752795), 0.0)
sin0 = Sin()
regulaFalsiSolver1 = RegulaFalsiSolver((-2471.99700671))
allowedSolution0 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver1.solve(193, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2471.99700671), (-225.0), allowedSolution0)

# Test 18472
# --- translated method: test18472 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
illinoisSolver0 = IllinoisSolver((-1614.959), (-2471.99700671), 0.0)
sin0 = Sin()
regulaFalsiSolver1 = RegulaFalsiSolver((-2471.99700671))
allowedSolution0 = AllowedSolution.BELOW_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver1.solve(193, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2471.99700671), (-225.0), allowedSolution0)

# Test 18474
# --- translated method: test18474 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
illinoisSolver0 = IllinoisSolver((-2471.99700671), (-2471.99700671), 0.0)
sin0 = Sin()
regulaFalsiSolver1 = RegulaFalsiSolver((-2471.99700671))
allowedSolution0 = AllowedSolution.BELOW_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver1.solve(193, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2471.99700671), (-225.0), allowedSolution0)

# Test 18441
# --- translated method: test18441 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
illinoisSolver0 = IllinoisSolver((-1614.959), (-4156.801062929601), 0.0)
sin0 = Sin()
regulaFalsiSolver1 = RegulaFalsiSolver((-2471.99700671))
allowedSolution0 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver1.solve(193, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2471.99700671), (-225.0), allowedSolution0)

# Test 13523
# --- translated method: test13523 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
illinoisSolver0 = IllinoisSolver((-1614.959), (-2471.99700671), 0.46858190584798315)
sin0 = Sin()
regulaFalsiSolver1 = RegulaFalsiSolver((-2471.99700671))
allowedSolution0 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver1.solve(193, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2471.99700671), (-225.0), allowedSolution0)

# Test 13513
# --- translated method: test13513 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
illinoisSolver0 = IllinoisSolver((-1614.959), (-2471.99700671), 0.0)
sin0 = Sin()
regulaFalsiSolver1 = RegulaFalsiSolver((-2471.99700671))
allowedSolution0 = AllowedSolution.ANY_SIDE
double0 = regulaFalsiSolver1.solve_original(193, sin0, (-2764.364889101515), (-630.3376163618259), (-225.0), allowedSolution0)
allowedSolution1 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver1.solve(193, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2471.99700671), (-225.0), allowedSolution1)

# Test 13510
# --- translated method: test13510 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
illinoisSolver0 = IllinoisSolver((-1614.959), (-2471.99700671), 0.0)
sin0 = Sin()
regulaFalsiSolver1 = RegulaFalsiSolver((-2471.99700671))
allowedSolution0 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver1.solve(193, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2471.99700671), (-225.0), allowedSolution0)

# Test 12792
# --- translated method: test12792 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
sin0 = Sin()
regulaFalsiSolver1 = RegulaFalsiSolver((-2471.99700671))
allowedSolution0 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver1.solve(193, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2471.99700671), (-225.0), allowedSolution0)

# Test 12361
# --- translated method: test12361 ---
illinoisSolver0 = IllinoisSolver(0.0, 0.0, (-1614.959))
sin0 = Sin()
regulaFalsiSolver0 = RegulaFalsiSolver((-4157.855752795))
allowedSolution0 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(193, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-4157.855752795), 1693.846322, allowedSolution0)

# Test 11545
# --- translated method: test11545 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
illinoisSolver0 = IllinoisSolver((-1614.959), (-2471.99700671), (-2471.99700671))
sin0 = Sin()
regulaFalsiSolver1 = RegulaFalsiSolver((-2471.99700671))
allowedSolution0 = AllowedSolution.BELOW_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver1.solve(193, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2471.99700671), (-225.0), allowedSolution0)

# Test 18438
# --- translated method: test18438 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(288, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 1836.0, allowedSolution0)

# Test 12911
# --- translated method: test12911 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double0 = regulaFalsiSolver0.solve(288, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 1836.0, allowedSolution0)
int0 = 64
double1 = (-20.62072717)
# Undeclared exception: org.apache.commons.math.exception.NoBracketingException
# function values at endpoints do not have different signs, endpoints: [-20.621, 1,105.841], values: [-0.98, -0]
regulaFalsiSolver0.solve(64, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-20.62072717), 1105.8406130636074, (-11.431044873469709), allowedSolution0)

# Test 9690
# --- translated method: test9690 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
sin1 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
allowedSolution1 = AllowedSolution.LEFT_SIDE
double0 = regulaFalsiSolver0.solve(873, JObject(sin1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.570796251296997, JDouble(873), allowedSolution0)
double1 = regulaFalsiSolver0.doSolve()
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [1,074.117, 380.133]
regulaFalsiSolver0.solve(873, JObject(sin1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1074.1172475225867, 380.13271108436123, allowedSolution1)

# Test 8595
# --- translated method: test8595 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
illinoisSolver0 = IllinoisSolver((-2471.99700671), (-2471.99700671), (-0.7484755649695959))
sin0 = Sin()
int0 = regulaFalsiSolver0.getEvaluations()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
double0 = regulaFalsiSolver0.solve(1561, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-0.06533811760197786), 0.8883721328058414, 0.8883721328058414, allowedSolution0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(193, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2471.99700671), (-225.0), allowedSolution0)

# Test 4753
# --- translated method: test4753 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(4569, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.5, 349.64364, 0.5, allowedSolution0)

# Test 4351
# --- translated method: test4351 ---
illinoisSolver0 = IllinoisSolver(0.0, 40.19140625, 40.19140625)
sin0 = Sin()
regulaFalsiSolver0 = RegulaFalsiSolver(0.0)
allowedSolution0 = AllowedSolution.ABOVE_SIDE
double0 = regulaFalsiSolver0.solve(3684, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3.141592653589793), 321.9, 40.19140625, allowedSolution0)
allowedSolution1 = AllowedSolution.ABOVE_SIDE
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooLargeException
# endpoints do not specify an interval: [3,684, -117.647]
regulaFalsiSolver0.solve(1720, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble(3684), (-117.646792745), allowedSolution1)

# Test 3921
# --- translated method: test3921 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
sin1 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(349, JObject(sin1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 11.0, 1220.7122435, allowedSolution0)

# Test 22092
# --- translated method: test22092 ---
power0 = Power((-828))
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
regulaFalsiSolver0 = RegulaFalsiSolver((-828))
double0 = regulaFalsiSolver0.solve(219, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 13.07, 1580.4122721399995, allowedSolution0)
double1 = regulaFalsiSolver0.doSolve()
double2 = regulaFalsiSolver0.doSolve()
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
illinoisSolver0 = IllinoisSolver()
double3 = illinoisSolver0.solve(4, JObject(power0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0, 13.07, allowedSolution0)
logistic0 = Logistic((-1231), 0.3432179608534359, (-828), 13.07, 1.0E-6, 13.07)
univariateRealFunction0 = logistic0.derivative()
double4 = illinoisSolver0.solve(288, univariateRealFunction0, 1.0, 13.07, 1441.991027997715)
double5 = regulaFalsiSolver0.solve(1983, univariateRealFunction0, JDouble((-1231)), 13.07, 1.23046875, allowedSolution0)
double6 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY
baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values()
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 13.07
doubleArray0[1] = 13.07
doubleArray0[2] = 1.23046875
doubleArray0[3] = JDouble((-1231))
doubleArray0[4] = 1.23046875
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction1 = polynomialFunction0.derivative()
allowedSolution1 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(288, univariateRealFunction1, 0.5, 1133.854, 1441.991027997715, allowedSolution1)

# Test 21451
# --- translated method: test21451 ---
power0 = Power((-828))
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
regulaFalsiSolver0 = RegulaFalsiSolver((-828))
double0 = regulaFalsiSolver0.solve(219, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 13.07, 1580.4122721399995, allowedSolution0)
double1 = regulaFalsiSolver0.doSolve()
double2 = regulaFalsiSolver0.doSolve()
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
illinoisSolver0 = IllinoisSolver()
double3 = illinoisSolver0.solve(4, JObject(power0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0, 35.7335207, allowedSolution0)
logistic0 = Logistic((-1214), 0.3432179608534359, (-828), 35.7335207, (-0.9562847200018806), 35.7335207)
univariateRealFunction0 = logistic0.derivative()
double4 = illinoisSolver0.solve(288, univariateRealFunction0, 1.0, 35.7335207, 1441.991027997715)
double5 = regulaFalsiSolver0.solve(1983, univariateRealFunction0, JDouble((-1214)), 35.7335207, 1.23046875, allowedSolution0)
double6 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY
baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values()
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 35.7335207
doubleArray0[1] = 35.7335207
doubleArray0[2] = 1.23046875
doubleArray0[3] = JDouble((-1214))
doubleArray0[4] = 1.23046875
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction1 = polynomialFunction0.derivative()
allowedSolution1 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(288, univariateRealFunction1, 0.5, 1133.854, 1441.991027997715, allowedSolution1)

# Test 20396
# --- translated method: test20396 ---
power0 = Power((-828))
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
regulaFalsiSolver0 = RegulaFalsiSolver((-828))
double0 = regulaFalsiSolver0.solve(219, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 13.07, 1580.4122721399995, allowedSolution0)
double1 = regulaFalsiSolver0.doSolve()
double2 = regulaFalsiSolver0.doSolve()
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
illinoisSolver0 = IllinoisSolver()
double3 = illinoisSolver0.solve(4, JObject(power0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0, 35.7335207, allowedSolution0)
logistic0 = Logistic((-1214), 0.3432179608534359, (-828), 35.7335207, 1.0E-6, 35.7335207)
univariateRealFunction0 = logistic0.derivative()
double4 = illinoisSolver0.solve(288, univariateRealFunction0, 1.0, 35.7335207, 1441.991027997715)
double5 = regulaFalsiSolver0.solve(1983, univariateRealFunction0, JDouble((-1214)), 35.7335207, 1.23046875, allowedSolution0)
double6 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY
baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values()
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 35.7335207
doubleArray0[1] = 35.7335207
doubleArray0[2] = 1.23046875
doubleArray0[3] = JDouble((-1214))
doubleArray0[4] = 1.23046875
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction1 = polynomialFunction0.derivative()
allowedSolution1 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(288, univariateRealFunction1, 0.5, 1133.854, 1441.991027997715, allowedSolution1)

# Test 19203
# --- translated method: test19203 ---
power0 = Power((-828))
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
regulaFalsiSolver0 = RegulaFalsiSolver((-828))
double0 = regulaFalsiSolver0.solve(219, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 13.07, 1580.4122721399995, allowedSolution0)
double1 = regulaFalsiSolver0.doSolve()
double2 = regulaFalsiSolver0.doSolve()
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
illinoisSolver0 = IllinoisSolver()
double3 = illinoisSolver0.solve(4, JObject(power0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0, 35.7335207, allowedSolution0)
logistic0 = Logistic((-1231), 0.3432179608534359, (-828), 35.7335207, 1.0E-6, 35.7335207)
univariateRealFunction0 = logistic0.derivative()
double4 = illinoisSolver0.solve(288, univariateRealFunction0, 1.0, 35.7335207, 1441.991027997715)
double5 = regulaFalsiSolver0.solve(1983, univariateRealFunction0, JDouble((-1231)), 35.7335207, 1.23046875, allowedSolution0)
double6 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY
baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values()
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 35.7335207
doubleArray0[1] = 35.7335207
doubleArray0[2] = 1.23046875
doubleArray0[3] = JDouble((-1231))
doubleArray0[4] = 1.23046875
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction1 = polynomialFunction0.derivative()
allowedSolution1 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(288, univariateRealFunction1, 0.5, 1133.854, 1441.991027997715, allowedSolution1)

# Test 23608
# --- translated method: test23608 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(288, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 1836.0, allowedSolution0)

# Test 23435
# --- translated method: test23435 ---
power0 = Power((-828))
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
regulaFalsiSolver0 = RegulaFalsiSolver((-828))
double0 = regulaFalsiSolver0.solve(219, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 13.07, 1580.4122721399995, allowedSolution0)
double1 = regulaFalsiSolver0.doSolve()
double2 = regulaFalsiSolver0.doSolve()
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
illinoisSolver0 = IllinoisSolver()
double3 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY
logistic0 = Logistic((-1231), 0.3432179608534359, (-828), 1.0E-6, 1.0E-6, 1.0E-6)
univariateRealFunction0 = logistic0.derivative()
double4 = illinoisSolver0.solve(288, univariateRealFunction0, 1.0, 1.0E-6, 1441.991027997715)
double5 = regulaFalsiSolver0.solve(1983, univariateRealFunction0, JDouble((-1231)), 1.0, 1.0E-6, allowedSolution0)
double6 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY
baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values()
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 1.0E-6
doubleArray0[1] = 1.0
doubleArray0[2] = 1441.991027997715
doubleArray0[3] = JDouble((-1231))
doubleArray0[4] = JDouble(219)
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction1 = polynomialFunction0.derivative()
allowedSolution1 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.apache.commons.math.exception.NoBracketingException
# function values at endpoints do not have different signs, endpoints: [0.5, 1,133.854], values: [629.241, 1,272,210,230,025.04]
regulaFalsiSolver0.solve(288, univariateRealFunction1, 0.5, 1133.854, 1441.991027997715, allowedSolution1)

# Test 12049
# --- translated method: test12049 ---
illinoisSolver0 = IllinoisSolver(1.0E-6, 1.0E-6, 1.0E-6)
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
regulaFalsiSolver0 = RegulaFalsiSolver((-829))
allowedSolution1 = AllowedSolution.ABOVE_SIDE
int0 = regulaFalsiSolver0.getEvaluations()
double0 = regulaFalsiSolver0.solve(2126885791, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-6, 608.379899068, allowedSolution1)
regulaFalsiSolver0.setup(712830753, sin0, 0.11764700710773468, (-2.3761690138388237E-14), 1580.4122721399995)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(229, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 13.62361489883999, 1580.4122721399995, allowedSolution0)

# Test 10178
# --- translated method: test10178 ---
int0 = (-828)
power0 = Power((-828))
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
regulaFalsiSolver0 = RegulaFalsiSolver((-828))
int1 = 219
double0 = 13.07
double1 = regulaFalsiSolver0.solve(219, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 13.07, 1580.4122721399995, allowedSolution0)
double2 = regulaFalsiSolver0.doSolve()
double3 = regulaFalsiSolver0.doSolve()
illinoisSolver0 = IllinoisSolver(219)
double4 = illinoisSolver0.solve(219, JObject(power0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 13.07, 1.1441884573995478, allowedSolution0)
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (-352) exceeded: evaluations
illinoisSolver0.solve((-352), JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-6, (-732.0), 1881.6721)

# Test 9696
# --- translated method: test9696 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
allowedSolution0 = AllowedSolution.BELOW_SIDE
double0 = regulaFalsiSolver0.solve(232, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1235.243777), JDouble(232), 13.05775081725642, allowedSolution0)
cbrt0 = Cbrt()
allowedSolution1 = AllowedSolution.RIGHT_SIDE
double1 = regulaFalsiSolver0.solve(5, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble((-2112)), 1.0E-6, allowedSolution1)
cosh0 = Cosh()
# Undeclared exception: org.apache.commons.math.exception.NoBracketingException
# function values at endpoints do not have different signs, endpoints: [-1,948.634, -919.64], values: [\u221E, \u221E]
regulaFalsiSolver0.solve(179, JObject(cosh0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1948.634), (-919.6396244), allowedSolution1)

# Test 9633
# --- translated method: test9633 ---
power0 = Power((-828))
sin0 = Sin()
regulaFalsiSolver0 = RegulaFalsiSolver((-828))
int0 = 1256
allowedSolution0 = AllowedSolution.BELOW_SIDE
double0 = regulaFalsiSolver0.solve(1256, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-571.772), 0.015364624059747823, allowedSolution0)
double1 = regulaFalsiSolver0.doSolve()
double2 = regulaFalsiSolver0.doSolve()
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
double3 = regulaFalsiSolver0.doSolve()
double4 = 3316.3843250141
allowedSolution1 = AllowedSolution.ABOVE_SIDE
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (-828) exceeded: evaluations
regulaFalsiSolver0.solve((-828), JObject(power0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.015364624059747823, 3316.3843250141, allowedSolution1)

# Test 7992
# --- translated method: test7992 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
int0 = 232
allowedSolution0 = AllowedSolution.BELOW_SIDE
double0 = regulaFalsiSolver0.solve(232, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1235.243777), JDouble(232), 13.05775081725642, allowedSolution0)
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (-2,112) exceeded: evaluations
regulaFalsiSolver0.solve((-2112), JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-6)

# Test 5494
# --- translated method: test5494 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(652, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1235.243777), JDouble(652), 13.05775081725642, allowedSolution0)

# Test 5206
# --- translated method: test5206 ---
power0 = Power((-828))
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
regulaFalsiSolver0 = RegulaFalsiSolver((-828))
regulaFalsiSolver1 = RegulaFalsiSolver(0.11547383268744818, 1915.0, (-2433.43816357))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(235, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble((-828)), (-3.2567233800787843E-25), allowedSolution0)

# Test 4953
# --- translated method: test4953 ---
power0 = Power((-828))
sin0 = Sin()
illinoisSolver0 = IllinoisSolver((-828), 1.0E-6, 1.0E-6)
power1 = Power((-1205.00448053))
sin1 = Sin()
regulaFalsiSolver0 = RegulaFalsiSolver((-829))
allowedSolution0 = AllowedSolution.RIGHT_SIDE
double0 = regulaFalsiSolver0.solve(1716, JObject(sin1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2330.0), 1580.4122721399995, allowedSolution0)
# Undeclared exception: org.apache.commons.math.exception.NoBracketingException
# function values at endpoints do not have different signs, endpoints: [-842.958, 0], values: [\uFFFD, \u221E]
regulaFalsiSolver0.solve(1716, JObject(power1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-842.958), 1.0E-6, (-754.3739184597), allowedSolution0)

# Test 3241
# --- translated method: test3241 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
int0 = 232
allowedSolution0 = AllowedSolution.RIGHT_SIDE
double0 = regulaFalsiSolver0.solve(232, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1235.243777), JDouble(232), 13.05775081725642, allowedSolution0)
illinoisSolver0 = IllinoisSolver(232, 13.05775081725642)
int1 = 3
# Undeclared exception: org.apache.commons.math.exception.NoBracketingException
# function values at endpoints do not have different signs, endpoints: [-1,966.13, 2,388.032], values: [0.486, 0.409]
illinoisSolver0.solve(3, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1966.13), 2388.032, allowedSolution0)

# Test 1729
# --- translated method: test1729 ---
illinoisSolver0 = IllinoisSolver(1.0E-6, 1.0E-6, 1.0E-6)
power0 = Power((-829))
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
regulaFalsiSolver0 = RegulaFalsiSolver((-829))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(219, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 13.62361489883999, 1580.4122721399995, allowedSolution0)

# Test 18206
# --- translated method: test18206 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(288, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 1836.0, allowedSolution0)

# Test 17631
# --- translated method: test17631 ---
illinoisSolver0 = IllinoisSolver((-3048.90453913768))
atan0 = Atan()
illinoisSolver1 = IllinoisSolver((-3048.90453913768))
allowedSolution0 = AllowedSolution.LEFT_SIDE
regulaFalsiSolver0 = RegulaFalsiSolver(0.3333333333332802, (-1065.5388232321984))
expm1_0 = Expm1()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(1801, JObject(expm1_0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-131.9688003216584), JDouble(68), allowedSolution0)

# Test 18144
# --- translated method: test18144 ---
illinoisSolver0 = IllinoisSolver((-3048.90453913768))
atan0 = Atan()
double0 = (-1065.5388232321984)
allowedSolution0 = AllowedSolution.ABOVE_SIDE
regulaFalsiSolver0 = RegulaFalsiSolver((-3048.90453913768), (-1065.5388232321984), 0.3333333333332802)
expm1_0 = Expm1()
double1 = (-104.12121432618684)
# Undeclared exception: org.apache.commons.math.exception.TooManyEvaluationsException
# illegal state: maximal count (89) exceeded: evaluations
regulaFalsiSolver0.solve(89, JObject(expm1_0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-104.12121432618684), JDouble(89), allowedSolution0)

# Test 18416
# --- translated method: test18416 ---
illinoisSolver0 = IllinoisSolver((-3048.90453913768))
atan0 = Atan()
illinoisSolver1 = IllinoisSolver((-1065.5388232321984), (-3048.90453913768))
allowedSolution0 = AllowedSolution.ANY_SIDE
regulaFalsiSolver0 = RegulaFalsiSolver(0.3333333333332802, (-1065.5388232321984))
expm1_0 = Expm1()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
regulaFalsiSolver0.solve(1817, JObject(expm1_0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-131.9688003216584), JDouble(89), allowedSolution0)
