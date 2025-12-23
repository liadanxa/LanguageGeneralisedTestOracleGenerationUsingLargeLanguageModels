# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_50\PassingTests.java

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

# Test 864
# --- translated method: test864 ---
illinoisSolver0 = IllinoisSolver()
minus0 = Minus()
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
double0 = illinoisSolver0.solve(69, JObject(minus0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble((-1)), 0.25, (-4206.966633143545))

# Test 4735
# --- translated method: test4735 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
double0 = (-3115.28)
int0 = 5
rint0 = Rint()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double1 = regulaFalsiSolver0.solve(5, JObject(rint0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3115.28), JDouble(5), allowedSolution0)

# Test 4437
# --- translated method: test4437 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
rint0 = Rint()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double0 = regulaFalsiSolver0.solve(5, JObject(rint0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3115.28), JDouble(5), allowedSolution0)

# Test 4124
# --- translated method: test4124 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
rint0 = Rint()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double0 = regulaFalsiSolver0.solve(5, JObject(rint0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3115.28), JDouble(5), allowedSolution0)

# Test 4123
# --- translated method: test4123 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
rint0 = Rint()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double0 = regulaFalsiSolver0.solve(5, JObject(rint0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3115.28), JDouble(5), allowedSolution0)

# Test 3968
# --- translated method: test3968 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
double0 = (-3115.28)
rint0 = Rint()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double1 = regulaFalsiSolver0.solve(5, JObject(rint0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3115.28), JDouble(5), allowedSolution0)

# Test 3534
# --- translated method: test3534 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
rint0 = Rint()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double0 = regulaFalsiSolver0.solve(5, JObject(rint0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3115.28), JDouble(5), allowedSolution0)

# Test 4370
# --- translated method: test4370 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
double0 = (-3115.28)
int0 = 5
rint0 = Rint()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double1 = regulaFalsiSolver0.solve(5, JObject(rint0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3115.28), JDouble(5), allowedSolution0)

# Test 4732
# --- translated method: test4732 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
atan0 = Atan()
double0 = 1.0E-6
allowedSolution0 = AllowedSolution.RIGHT_SIDE
double1 = (-3958.4085483207164)
double2 = regulaFalsiSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3958.4085483207164), 1.0E-6, allowedSolution0)
double3 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY
regulaFalsiSolver1 = RegulaFalsiSolver()
ulp0 = Ulp()
logit0 = Logit((-3958.4085483207164), 8388607)
allowedSolution1 = AllowedSolution.RIGHT_SIDE
int0 = 404350951
double4 = regulaFalsiSolver0.solve(404350951, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-171.4), JDouble(404350951), allowedSolution1)

# Test 4666
# --- translated method: test4666 ---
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
double3 = regulaFalsiSolver0.solve(404350951, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-171.4), JDouble(404350951), allowedSolution1)

# Test 4127
# --- translated method: test4127 ---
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
double3 = regulaFalsiSolver0.solve(404350948, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-171.4), JDouble(404350948), allowedSolution1)

# Test 4780
# --- translated method: test4780 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
int0 = 1185
int1 = 5
rint0 = Rint()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double0 = regulaFalsiSolver0.solve(5, JObject(rint0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3115.28), JDouble(5), allowedSolution0)

# Test 606
# --- translated method: test606 ---
double0 = 0.0
regulaFalsiSolver0 = RegulaFalsiSolver(0.0)
int0 = 1291
sigmoid0 = Sigmoid()
univariateRealFunction0 = sigmoid0.derivative()
univariateRealFunction1 = sigmoid0.derivative()
univariateRealFunction2 = sigmoid0.derivative()
univariateRealFunction3 = sigmoid0.derivative()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
illinoisSolver0 = IllinoisSolver(1134.0, (-2475.28066193513), 1291)
double1 = illinoisSolver0.solve(1527300534, univariateRealFunction2, 0.0, JDouble(1527300534), allowedSolution0)

# Test 3581
# --- translated method: test3581 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
atan0 = Atan()
pegasusSolver0 = PegasusSolver()
allowedSolution0 = AllowedSolution.ABOVE_SIDE
double0 = pegasusSolver0.solve(8388607, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 953.285973820353, allowedSolution0)

# Test 7988
# --- translated method: test7988 ---
illinoisSolver0 = IllinoisSolver(0.0, 40.19140625, 40.19140625)
sin0 = Sin()
regulaFalsiSolver0 = RegulaFalsiSolver(0.0)
int0 = regulaFalsiSolver0.getEvaluations()
allowedSolution0 = AllowedSolution.ANY_SIDE
double0 = regulaFalsiSolver0.solve(193, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-874.39484591425), 40.19140625, allowedSolution0)

# Test 471
# --- translated method: test471 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double0 = regulaFalsiSolver0.solve(288, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 1836.0, allowedSolution0)

# Test 1964
# --- translated method: test1964 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
double0 = regulaFalsiSolver0.solve(232, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1235.243777), JDouble(232), 13.05775081725642, allowedSolution0)

# Test 13504
# --- translated method: test13504 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
regulaFalsiSolver1 = RegulaFalsiSolver(1.01, 1.01, 1.01)
minus0 = Minus()
allowedSolution0 = AllowedSolution.BELOW_SIDE
double0 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY
sinh0 = Sinh()
allowedSolution1 = AllowedSolution.RIGHT_SIDE
double1 = regulaFalsiSolver1.solve(10, JObject(sinh0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-214.1948), JDouble(427), allowedSolution1)

# Test 12772
# --- translated method: test12772 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
allowedSolution0 = AllowedSolution.ABOVE_SIDE
double0 = regulaFalsiSolver0.solve(2056, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2.592021113628458), JDouble(2056), (-2.592021113628458), allowedSolution0)
ulp0 = Ulp()
regulaFalsiSolver1 = RegulaFalsiSolver(529.1, 529.1, 2056)
regulaFalsiSolver1.setup(2056, sin0, (-1403.54859384), 1.125, 2056)
tanh0 = Tanh()
double1 = regulaFalsiSolver1.solve(3, JObject(tanh0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2.592021113628458), JDouble(2056), allowedSolution0)

# Test 6845
# --- translated method: test6845 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
int0 = regulaFalsiSolver0.getEvaluations()
boolean0 = regulaFalsiSolver0.isSequence(2.3841857910019882E-8, 2.3841857910019882E-8, (-1.0))
double0 = regulaFalsiSolver0.solve(1416, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble(0), JDouble(0), allowedSolution0)
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values()
log0 = Log()
allowedSolution1 = AllowedSolution.LEFT_SIDE
double1 = regulaFalsiSolver0.solve(1416, JObject(log0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0014062264545998172, JDouble(1416), 0.0, allowedSolution1)

# Test 22447
# --- translated method: test22447 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
allowedSolution0 = AllowedSolution.ABOVE_SIDE
double0 = regulaFalsiSolver0.solve(261, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.003, JDouble(261), allowedSolution0)
double1 = regulaFalsiSolver0.doSolve()
double2 = 545.7991356
double3 = regulaFalsiSolver0.solve(261, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 0.003, 3.141592653589793)

# Test 23009
# --- translated method: test23009 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
int0 = 261
allowedSolution0 = AllowedSolution.BELOW_SIDE
double0 = regulaFalsiSolver0.solve(261, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.003, JDouble(261), allowedSolution0)

# Test 20911
# --- translated method: test20911 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
sin0 = Sin()
int0 = 261
allowedSolution0 = AllowedSolution.BELOW_SIDE
double0 = regulaFalsiSolver0.solve(261, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.003, JDouble(261), allowedSolution0)

# Test 3094
# --- translated method: test3094 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double0 = regulaFalsiSolver0.solve(288, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 1836.0, allowedSolution0)

# Test 17796
# --- translated method: test17796 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
sin0 = Sin()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
double0 = regulaFalsiSolver0.solve(288, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 1836.0, allowedSolution0)

# Test 3920
# --- translated method: test3920 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
rint0 = Rint()
double0 = regulaFalsiSolver0.solve(3199, JObject(rint0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble(3199), 1.0E-6)

# Test 5616
# --- translated method: test5616 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1.0))
harmonicOscillator0 = HarmonicOscillator(1114.5975170337613, 3915, 3915)
allowedSolution0 = AllowedSolution.RIGHT_SIDE
double0 = regulaFalsiSolver0.solve(3915, JObject(harmonicOscillator0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 2.459335770279047E-7, JDouble(3915), allowedSolution0)

# Test 16763
# --- translated method: test16763 ---
regulaFalsiSolver0 = RegulaFalsiSolver(1.4456468917292502E-16)
tan0 = Tan()
double0 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY
allowedSolution0 = AllowedSolution.RIGHT_SIDE
double1 = regulaFalsiSolver0.solve(1131, JObject(tan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3340.5612210126214), 1.0E-6, allowedSolution0)
pegasusSolver0 = PegasusSolver((-0.5), 1.4456468917292502E-16, (-0.16517077182996456))
double2 = pegasusSolver0.solve_original(1131, tan0, (-0.5), 1.5188589857594449E-18, 1.5188589857594449E-18, allowedSolution0)
regulaFalsiSolver1 = RegulaFalsiSolver(2229.0, (-679.1099242337))
cos0 = Cos()
double3 = regulaFalsiSolver0.solve(1131, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 46.958813834181, 527.2137689789657, allowedSolution0)

# Test 2473
# --- translated method: test2473 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double0 = regulaFalsiSolver0.solve(288, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 1836.0, allowedSolution0)
allowedSolution1 = AllowedSolution.RIGHT_SIDE
double1 = regulaFalsiSolver0.solve(13335247, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0, JDouble(13335247), allowedSolution1)

# Test 10689
# --- translated method: test10689 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
sin0 = Sin()
allowedSolution0 = AllowedSolution.LEFT_SIDE
regulaFalsiSolver1 = RegulaFalsiSolver((-1.0), (-1.0), 973.103)
int0 = 138
double0 = regulaFalsiSolver1.solve(138, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.15266333315164185, 2041.0, allowedSolution0)
allowedSolution1 = AllowedSolution.ANY_SIDE
double1 = regulaFalsiSolver0.solve(138, JObject(sin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 973.103, 981.8558539999159, (-1.0), allowedSolution1)

# Test 11363
# --- translated method: test11363 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-6.632541523548316))
signum0 = Signum()
double0 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY
allowedSolution0 = AllowedSolution.ANY_SIDE
double1 = regulaFalsiSolver0.solve(2148, JObject(signum0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-8.489433698245461), 490.798, JDouble(2148), allowedSolution0)

# Test 6429
# --- translated method: test6429 ---
double0 = (-31.13251033464838)
illinoisSolver0 = IllinoisSolver((-31.13251033464838))
tanh0 = Tanh()
double1 = illinoisSolver0.solve(62, JObject(tanh0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0, JDouble(62), (-31.13251033464838))
gaussian0 = Gaussian()
allowedSolution0 = AllowedSolution.BELOW_SIDE
double2 = illinoisSolver0.solve(555, JObject(tanh0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble((-3977)), JDouble(62), allowedSolution0)

# Test 20
# --- translated method: test20_dup1 ---
illinoisSolver0 = IllinoisSolver((-913.4972), (-913.4972), (-913.4972))
int0 = 2383
harmonicOscillator0 = HarmonicOscillator(2383, 0.0, 0.875)
univariateRealFunction0 = harmonicOscillator0.derivative()
double0 = illinoisSolver0.solve(1059, univariateRealFunction0, (-877.488415), (-755.2973226), 0.0)

# Test 18
# --- translated method: test18 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-7.44321345601866E-11), (-7.44321345601866E-11), (-1.0))
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
power0 = Power((-1993))
double0 = regulaFalsiSolver0.solve(2, JObject(power0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-7.44321345601866E-11), JDouble(2), 644.845345901)

# Test 4099
# --- translated method: test4099 ---
tanh0 = Tanh()
regulaFalsiSolver0 = RegulaFalsiSolver(3.0149601153530493E11)
int0 = 1596
allowedSolution0 = AllowedSolution.RIGHT_SIDE
double0 = regulaFalsiSolver0.solve(1596, JObject(tanh0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-182.36585527259936), JDouble(1596), JDouble(1596), allowedSolution0)
double1 = regulaFalsiSolver0.doSolve()
logistic0 = Logistic((-704.2524542801272), 1596, 706.8170723637003, (-301.0), 706.8170723637003, 706.8170723637003)
univariateRealFunction0 = logistic0.derivative()
double2 = regulaFalsiSolver0.solve(730, univariateRealFunction0, (-704.2524542801272), (-750.58), 3.0149601153530493E11)

# Test 7641
# --- translated method: test7641 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 6442
# --- translated method: test6442 ---
tanh0 = Tanh()
regulaFalsiSolver0 = RegulaFalsiSolver(1394.43637, (-2421.87678473))
exp0 = Exp()
sinh0 = Sinh()
double0 = regulaFalsiSolver0.solve(2, JObject(exp0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3821.34), 0.0)
double1 = 13.893483243923075
int0 = regulaFalsiSolver0.getMaxEvaluations()
illinoisSolver0 = IllinoisSolver((-2421.87678473))
allowedSolution0 = AllowedSolution.ABOVE_SIDE
double2 = illinoisSolver0.solve(4, JObject(exp0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), (-3821.34), allowedSolution0)

# Test 2330
# --- translated method: test2330 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
harmonicOscillator0 = HarmonicOscillator(2003294165, (-2891.093), 0.5)
univariateRealFunction0 = harmonicOscillator0.derivative()
allowedSolution0 = AllowedSolution.ANY_SIDE
double0 = regulaFalsiSolver0.solve(2003294165, univariateRealFunction0, (-2891.093), 646.96, allowedSolution0)

# Test 7280
# --- translated method: test7280 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(2003294165, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1050.9035563287898), JDouble(2003294165), (-5.321930148390082E-5))

# Test 1000
# --- translated method: test1000 ---
illinoisSolver0 = IllinoisSolver()
pegasusSolver0 = PegasusSolver(0.5, 0.5, 0.5)
int0 = 4367
cos0 = Cos()
allowedSolution0 = AllowedSolution.LEFT_SIDE
int1 = 5
double0 = pegasusSolver0.solve(5, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3684.26), (-1.0), allowedSolution0)

# Test 290
# --- translated method: test290 ---
double0 = 2.479773539153719E-5
double1 = (-3463.9)
regulaFalsiSolver0 = RegulaFalsiSolver(2.479773539153719E-5, (-3463.9), (-3463.9))
asin0 = Asin()
double2 = (-2098.878)
allowedSolution0 = AllowedSolution.LEFT_SIDE
double3 = regulaFalsiSolver0.solve(21, JObject(asin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2098.878), 0.0, allowedSolution0)
baseSecantSolver_Method0 = BaseSecantSolver.Method.valueOf("REGULA_FALSI")
int0 = 2287
logit0 = Logit()
double4 = regulaFalsiSolver0.solve(2287, JObject(asin0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0, 5.0103794955935567E-8, 6.123233995736766E-17, allowedSolution0)

# Test 3
# --- translated method: test3 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 3053
# --- translated method: test3053 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
regulaFalsiSolver1 = RegulaFalsiSolver(3408.8767398, 3408.8767398, 3408.8767398)
int0 = 986
double0 = regulaFalsiSolver1.solve(986, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1952.08405), JDouble(986), 2071.03106)

# Test 2245
# --- translated method: test2245 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 3
# --- translated method: test3_dup1 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 853
# --- translated method: test853 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 6479
# --- translated method: test6479 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 6417
# --- translated method: test6417 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 6364
# --- translated method: test6364 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 6041
# --- translated method: test6041 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 5952
# --- translated method: test5952 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 5651
# --- translated method: test5651 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 5628
# --- translated method: test5628 ---
cos0 = Cos()
int0 = 19
regulaFalsiSolver0 = RegulaFalsiSolver((-2002.655992394909), 19, 19)
allowedSolution0 = AllowedSolution.LEFT_SIDE
double0 = (-543.2)
double1 = regulaFalsiSolver0.solve(1042636698, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-543.2), 0.036, 0.41516044179785555, allowedSolution0)

# Test 3747
# --- translated method: test3747 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 3709
# --- translated method: test3709 ---
cos0 = Cos()
int0 = 19
regulaFalsiSolver0 = RegulaFalsiSolver((-2002.655992394909), 19, 19)
int1 = 1584190073
allowedSolution0 = AllowedSolution.LEFT_SIDE
double0 = regulaFalsiSolver0.solve(2350, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2002.655992394909), JDouble(1584190073), (-1825.7115702992503), allowedSolution0)

# Test 2845
# --- translated method: test2845 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 2682
# --- translated method: test2682 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 2127
# --- translated method: test2127 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 145
# --- translated method: test145 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
boolean0 = regulaFalsiSolver0.isSequence(19, 485.478282440628, 485.478282440628)
double0 = regulaFalsiSolver0.solve(19, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2002.655992394909), JDouble(19), 0.0)

# Test 3
# --- translated method: test3_dup2 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 1242
# --- translated method: test1242 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))
atanh0 = Atanh()
gaussian0 = Gaussian()
pegasusSolver0 = PegasusSolver(833.9474098332084, 0.2857142686843872)
int0 = 872
allowedSolution0 = AllowedSolution.ANY_SIDE
double1 = pegasusSolver0.solve(872, JObject(gaussian0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.523599, (-492.0), allowedSolution0)

# Test 122
# --- translated method: test122 ---
pegasusSolver0 = PegasusSolver(819.3930335104718, (-3642.761), 819.3930335104718)
int0 = 379
floor0 = Floor()
allowedSolution0 = AllowedSolution.BELOW_SIDE
double0 = pegasusSolver0.solve(379, JObject(floor0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.0E-6, (-1377.0073), allowedSolution0)
double1 = 1542.0
double2 = pegasusSolver0.solve(379, JObject(floor0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-59.4137843716), 2254.52458, 1542.0)

# Test 3
# --- translated method: test3_dup3 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 2455
# --- translated method: test2455 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))
pegasusSolver0 = PegasusSolver(1.0, 2, (-2028.6215220488))
log1p0 = Log1p()
illinoisSolver0 = IllinoisSolver(2972.29, 0.15774510928738947, 1.0)
sinc0 = Sinc()
double1 = illinoisSolver0.solve(125, JObject(sinc0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-275.2), 2054.73915397, 1.0)

# Test 1116
# --- translated method: test1116 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
illinoisSolver0 = IllinoisSolver((-0.2499999997677497), (-0.2499999997677497), 2.9469535256251344E-11)
double0 = illinoisSolver0.solve(34, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 2.9469535256251344E-11, JDouble(34), 1179.0)

# Test 6
# --- translated method: test6 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 705
# --- translated method: test705 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 37
# --- translated method: test37 ---
double0 = 0.0
regulaFalsiSolver0 = RegulaFalsiSolver(0.0, 0.0)
int0 = 633
gaussian0 = Gaussian()
univariateRealFunction0 = gaussian0.derivative()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double1 = regulaFalsiSolver0.solve(633, JObject(gaussian0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0, JDouble(633), allowedSolution0)

# Test 31
# --- translated method: test31 ---
illinoisSolver0 = IllinoisSolver(0.3333333333332802, 0.0, 0.0952233225107193)
logistic0 = Logistic(1024, 0.0952233225107193, (-750.45502576), (-1449.0), 3905.1584450094, 1024)
univariateRealFunction0 = logistic0.derivative()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
double0 = illinoisSolver0.solve(1024, univariateRealFunction0, (-588.76144308048), (-391.983742544), allowedSolution0)

# Test 6
# --- translated method: test6_dup1 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 513
# --- translated method: test513 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(1387, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble(1387), 2216.5836306, JDouble(1387))

# Test 6
# --- translated method: test6_dup2 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 1083
# --- translated method: test1083 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
log0 = Log()
allowedSolution0 = AllowedSolution.ABOVE_SIDE
int0 = 756
double0 = regulaFalsiSolver0.solve(756, JObject(log0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 4.9E-324, 1.000000000000002, 1.000000000000002, allowedSolution0)

# Test 78
# --- translated method: test78 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1352.7), 633.2016733)
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = JDouble((-1782))
doubleArray0[1] = JDouble((-1782))
doubleArray0[2] = JDouble(786)
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
regulaFalsiSolver0.setup((-1782), univariateRealFunction0, 0.0875862700108075, (-1782), 0.375)
sinh0 = Sinh()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
double0 = regulaFalsiSolver0.solve(786, JObject(sinh0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0, JDouble(786), allowedSolution0)

# Test 30
# --- translated method: test30_dup1 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
cos0 = Cos()
double0 = regulaFalsiSolver0.solve(606, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 888.145, (-0.9832151798743755))

# Test 12648
# --- translated method: test12648 ---
illinoisSolver0 = IllinoisSolver()
cos0 = Cos()
allowedSolution0 = AllowedSolution.BELOW_SIDE
int0 = 1762
double0 = illinoisSolver0.solve_original(1762, cos0, 0.19999954120254515, 939.1854459376394, 0.19999954120254515, allowedSolution0)
regulaFalsiSolver0 = RegulaFalsiSolver()
allowedSolution1 = AllowedSolution.ANY_SIDE
double1 = regulaFalsiSolver0.solve(1762, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1527.8254113141), 939.1854459376394, 83.2522053201296, allowedSolution1)

# Test 10684
# --- translated method: test10684 ---
illinoisSolver0 = IllinoisSolver()
atan0 = Atan()
regulaFalsiSolver0 = RegulaFalsiSolver(760, (-1.0), 760)
int0 = illinoisSolver0.getMaxEvaluations()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
double0 = regulaFalsiSolver0.solve(93, JObject(atan0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2103.9), JDouble(93), allowedSolution0)

# Test 10311
# --- translated method: test10311 ---
illinoisSolver0 = IllinoisSolver()
cos0 = Cos()
allowedSolution0 = AllowedSolution.BELOW_SIDE
double0 = illinoisSolver0.solve_original(1762, cos0, 0.19999954120254515, 939.1854459376394, 0.19999954120254515, allowedSolution0)
double1 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY
regulaFalsiSolver0 = RegulaFalsiSolver()
allowedSolution1 = AllowedSolution.ANY_SIDE
double2 = regulaFalsiSolver0.solve(1762, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1527.8254113141), 939.1854459376394, 1.0E-6, allowedSolution1)

# Test 1079
# --- translated method: test1079 ---
regulaFalsiSolver0 = RegulaFalsiSolver((-1671.0))
floor0 = Floor()
allowedSolution0 = AllowedSolution.ANY_SIDE
double0 = regulaFalsiSolver0.solve(8505, JObject(floor0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 4112.8, 1.0E-15, allowedSolution0)

# Test 166
# --- translated method: test166 ---
double0 = 0.0
illinoisSolver0 = IllinoisSolver(0.0, 111.71571717588)
int0 = 5
sinh0 = Sinh()
allowedSolution0 = AllowedSolution.ANY_SIDE
double1 = BaseSecantSolver.DEFAULT_ABSOLUTE_ACCURACY
double2 = (-1516.8672204513591)
double3 = illinoisSolver0.solve(5, JObject(sinh0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0, 0.0, (-1516.8672204513591))

# Test 7843
# --- translated method: test7843 ---
illinoisSolver0 = IllinoisSolver()
sinc0 = Sinc()
allowedSolution0 = AllowedSolution.RIGHT_SIDE
regulaFalsiSolver0 = RegulaFalsiSolver()
double0 = regulaFalsiSolver0.solve_original(234, sinc0, (-0.14456423950401773), 1275.43616025129, 234, allowedSolution0)
boolean0 = regulaFalsiSolver0.isBracketing(234, (-3376.067514))
double1 = regulaFalsiSolver0.solve(234, JObject(sinc0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-0.14456423950401773), 1482.7917694035932, 3123.4613)
allowedSolution1 = AllowedSolution.ABOVE_SIDE
double2 = regulaFalsiSolver0.solve(234, JObject(sinc0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2178.729), 1.0E-6, (-0.14456423950401773), allowedSolution1)

# Test 2224
# --- translated method: test2224 ---
double0 = (-3592.466613485425)
illinoisSolver0 = IllinoisSolver(3.141592653589793, (-261.4988196910046), (-3592.466613485425))
sinc0 = Sinc()
regulaFalsiSolver0 = RegulaFalsiSolver((-261.4988196910046))
int0 = 271238022
allowedSolution0 = AllowedSolution.ANY_SIDE
double1 = regulaFalsiSolver0.solve(12, JObject(sinc0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1601.412436007971), (-1.227385779425241E-22), (-261.4988196910046), allowedSolution0)

# Test 60
# --- translated method: test60 ---
pegasusSolver0 = PegasusSolver(5233.938, 5233.938, 0.0)
constant0 = Constant(0.0)
double0 = pegasusSolver0.solve(964, JObject(constant0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 2.0)
allowedSolution0 = AllowedSolution.ABOVE_SIDE
double1 = pegasusSolver0.solve(964, JObject(constant0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0, JDouble(964), allowedSolution0)

# Test 8021
# --- translated method: test8021 ---
cos0 = Cos()
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values()
allowedSolution0 = AllowedSolution.ANY_SIDE
regulaFalsiSolver0 = RegulaFalsiSolver()
double0 = regulaFalsiSolver0.solve(1321, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-7.963982740056283), JDouble(1321), 241.174608, allowedSolution0)

# Test 5224
# --- translated method: test5224 ---
double0 = (-737.0356)
illinoisSolver0 = IllinoisSolver(1.7029898543501842E-8, (-737.0356), 778.97987)
harmonicOscillator0 = HarmonicOscillator(778.97987, 2210.613, 778.97987)
univariateRealFunction0 = harmonicOscillator0.derivative()
regulaFalsiSolver0 = RegulaFalsiSolver()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double1 = regulaFalsiSolver0.solve(333, univariateRealFunction0, 1.0E-6, JDouble(333), 2210.613, allowedSolution0)

# Test 2554
# --- translated method: test2554 ---
int0 = Integer.MAX_VALUE
harmonicOscillator0 = HarmonicOscillator(1590.609, 1136.466, (-931.8727147308032))
univariateRealFunction0 = harmonicOscillator0.derivative()
pegasusSolver0 = PegasusSolver(Integer.MAX_VALUE, (-6.787521518742122E10), Integer.MAX_VALUE)
atan0 = Atan()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double0 = pegasusSolver0.solve(Integer.MAX_VALUE, JObject(harmonicOscillator0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1166.5949822), (-599.05171), allowedSolution0)

# Test 1905
# --- translated method: test1905 ---
harmonicOscillator0 = HarmonicOscillator(1590.609, 1136.466, (-931.8727147308032))
univariateRealFunction0 = harmonicOscillator0.derivative()
regulaFalsiSolver0 = RegulaFalsiSolver((-931.8727147308032), 3.145894820876798E-6)
double0 = 1.7519024462374344
allowedSolution0 = AllowedSolution.ABOVE_SIDE
double1 = regulaFalsiSolver0.solve(Integer.MAX_VALUE, univariateRealFunction0, 1.7519024462374344, JDouble(Integer.MAX_VALUE), (-1253.83078676), allowedSolution0)

# Test 1645
# --- translated method: test1645 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
harmonicOscillator0 = HarmonicOscillator(Integer.MAX_VALUE, (-1253.83078676), (-1253.83078676))
int0 = regulaFalsiSolver0.getEvaluations()
double0 = regulaFalsiSolver0.solve(216, JObject(harmonicOscillator0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 58.65068694393585, JDouble(Integer.MAX_VALUE), 3.141592653589793)

# Test 1399
# --- translated method: test1399 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
harmonicOscillator0 = HarmonicOscillator(Integer.MAX_VALUE, (-1253.83078676), (-1253.83078676))
int0 = regulaFalsiSolver0.getEvaluations()
double0 = regulaFalsiSolver0.solve(216, JObject(harmonicOscillator0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 3.141592653589793, JDouble(216), JDouble(1979))

# Test 4916
# --- translated method: test4916 ---
cos0 = Cos()
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values()
regulaFalsiSolver0 = RegulaFalsiSolver()
allowedSolution0 = AllowedSolution.ANY_SIDE
double0 = regulaFalsiSolver0.solve(415, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3063.702), 0.003, allowedSolution0)

# Test 4854
# --- translated method: test4854 ---
cos0 = Cos()
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values()
allowedSolution0 = AllowedSolution.ANY_SIDE
regulaFalsiSolver0 = RegulaFalsiSolver()
double0 = regulaFalsiSolver0.solve(1321, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-7.963982740056283), JDouble(1321), 241.174608, allowedSolution0)
baseSecantSolver_MethodArray2 = BaseSecantSolver.Method.values()
regulaFalsiSolver1 = RegulaFalsiSolver((-1034.257112932719))
regulaFalsiSolver2 = RegulaFalsiSolver(0.6816364377234341)
int0 = 2
allowedSolution1 = AllowedSolution.RIGHT_SIDE
double1 = regulaFalsiSolver1.solve(58, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 16.792855623746664, 1220.4227836459418, allowedSolution1)

# Test 4143
# --- translated method: test4143 ---
cos0 = Cos()
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values()
allowedSolution0 = AllowedSolution.ANY_SIDE
regulaFalsiSolver0 = RegulaFalsiSolver()
double0 = regulaFalsiSolver0.solve(1321, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-7.963982740056283), JDouble(1321), 241.174608, allowedSolution0)
baseSecantSolver_MethodArray2 = BaseSecantSolver.Method.values()
regulaFalsiSolver1 = RegulaFalsiSolver((-1034.257112932719))
int0 = 58
regulaFalsiSolver2 = RegulaFalsiSolver(0.6816364377234341)
int1 = 2
allowedSolution1 = AllowedSolution.RIGHT_SIDE
double1 = regulaFalsiSolver1.solve(58, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 16.792855623746664, 1220.4227836459418, allowedSolution1)

# Test 2074
# --- translated method: test2074 ---
cos0 = Cos()
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values()
regulaFalsiSolver0 = RegulaFalsiSolver()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double0 = regulaFalsiSolver0.solve(20, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), JDouble(20), 620.4645490210854, (-345.14978736), allowedSolution0)

# Test 1003
# --- translated method: test1003 ---
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
illinoisSolver0 = IllinoisSolver((-0.33333333333333287), (-0.33333333333333287), (-0.33333333333333287))
harmonicOscillator0 = HarmonicOscillator((-0.33333333333333287), (-0.982923297152725), (-0.982923297152725))
univariateRealFunction0 = harmonicOscillator0.derivative()
regulaFalsiSolver0 = RegulaFalsiSolver()
allowedSolution0 = AllowedSolution.LEFT_SIDE
regulaFalsiSolver1 = RegulaFalsiSolver()
tanh0 = Tanh()
double0 = regulaFalsiSolver1.solve(1071810766, JObject(tanh0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-0.33333333333333287), 1024.0, (-0.33333333333333287), allowedSolution0)

# Test 21
# --- translated method: test21 ---
regulaFalsiSolver0 = RegulaFalsiSolver()
harmonicOscillator0 = HarmonicOscillator(Integer.MAX_VALUE, (-1253.83078676), (-1253.83078676))
int0 = regulaFalsiSolver0.getEvaluations()
double0 = regulaFalsiSolver0.solve(216, JObject(harmonicOscillator0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 58.65068694393585, JDouble(Integer.MAX_VALUE), 3.141592653589793)

# Test 15
# --- translated method: test15 ---
illinoisSolver0 = IllinoisSolver(1.7029898543501842E-8, (-737.0356), 778.97987)
harmonicOscillator0 = HarmonicOscillator(778.97987, 2210.613, 778.97987)
univariateRealFunction0 = harmonicOscillator0.derivative()
regulaFalsiSolver0 = RegulaFalsiSolver()
allowedSolution0 = AllowedSolution.LEFT_SIDE
double0 = regulaFalsiSolver0.solve(333, univariateRealFunction0, 1.0E-6, JDouble(333), 2210.613, allowedSolution0)

# Test 6
# --- translated method: test6_dup3 ---
cos0 = Cos()
baseSecantSolver_MethodArray0 = BaseSecantSolver.Method.values()
baseSecantSolver_MethodArray1 = BaseSecantSolver.Method.values()
allowedSolution0 = AllowedSolution.ANY_SIDE
regulaFalsiSolver0 = RegulaFalsiSolver()
double0 = regulaFalsiSolver0.solve(1321, JObject(cos0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-7.963982740056283), JDouble(1321), 241.174608, allowedSolution0)

# Test 7713
# --- translated method: test7713 ---
tanh0 = Tanh()
regulaFalsiSolver0 = RegulaFalsiSolver(207, 0.0)
int0 = 828
inverse0 = Inverse()
signum0 = Signum()
double0 = (-1.0)
allowedSolution0 = AllowedSolution.ABOVE_SIDE
double1 = regulaFalsiSolver0.solve(207, JObject(inverse0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 7.2085765320074004E283, allowedSolution0)

# Test 7581
# --- translated method: test7581 ---
pegasusSolver0 = PegasusSolver()
tanh0 = Tanh()
regulaFalsiSolver0 = RegulaFalsiSolver()
regulaFalsiSolver1 = RegulaFalsiSolver()
regulaFalsiSolver0.setup(1475, tanh0, 286.621047, 228.38293908123, (-945.04297163465))
tanh1 = Tanh()
allowedSolution0 = AllowedSolution.ABOVE_SIDE
regulaFalsiSolver2 = RegulaFalsiSolver(286.621047)
double0 = regulaFalsiSolver0.solve(207, JObject(tanh1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-644.331888931603), JDouble(207), 0.0, allowedSolution0)

# Test 7059
# --- translated method: test7059 ---
pegasusSolver0 = PegasusSolver()
tanh0 = Tanh()
regulaFalsiSolver0 = RegulaFalsiSolver()
regulaFalsiSolver1 = RegulaFalsiSolver()
regulaFalsiSolver0.setup(1475, tanh0, 286.621047, 228.38293908123, (-945.04297163465))
tanh1 = Tanh()
allowedSolution0 = AllowedSolution.ABOVE_SIDE
regulaFalsiSolver2 = RegulaFalsiSolver(286.621047)
double0 = regulaFalsiSolver0.solve(207, JObject(tanh1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-644.331888931603), 87.48, 0.0, allowedSolution0)
