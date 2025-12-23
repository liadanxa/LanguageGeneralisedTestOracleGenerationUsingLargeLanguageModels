# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_73\PassingTests.java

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
from org.apache.commons.math.analysis.polynomials import PolynomialFunction
from org.apache.commons.math.analysis.polynomials import PolynomialFunctionLagrangeForm
from org.apache.commons.math.analysis.polynomials import PolynomialFunctionNewtonForm
from org.apache.commons.math.analysis.polynomials import PolynomialSplineFunction
from org.apache.commons.math.analysis.solvers import BrentSolver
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

# Test 15421
# --- translated method: test15421 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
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
double1 = brentSolver0.solve(JObject(polynomialFunction2, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3222.294379211836), Double.POSITIVE_INFINITY, 1.0E-15)

# Test 4411
# --- translated method: test4411 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
double0 = 441.439546525061
doubleArray0[2] = 441.439546525061
doubleArray0[4] = 0.0
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver()
brentSolver1 = BrentSolver(univariateRealFunction0)
double1 = brentSolver1.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3272.01793746763), 0.0, (-1525.306))

# Test 4157
# --- translated method: test4157 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
doubleArray0[0] = 1.0E-15
doubleArray0[1] = Double.NaN
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver()
brentSolver1 = BrentSolver(polynomialFunction0)
double0 = brentSolver0.solve(univariateRealFunction0, 1.0E-15, 441.439546525061, 1.3650310341758443)

# Test 3115
# --- translated method: test3115 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[1] = 259.08838858
doubleArray0[2] = 259.08838858
doubleArray0[3] = 441.439546525061
doubleArray0[4] = 259.08838858
doubleArray0[5] = (-1525.306)
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver(polynomialFunction0)
brentSolver0.functionValue = 3677.497493570201
brentSolver0.clearResult()
brentSolver1 = BrentSolver(univariateRealFunction0)
brentSolver1.setAbsoluteAccuracy(441.439546525061)
double0 = brentSolver1.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3272.01793746763), 441.439546525061, (-1464.75729))

# Test 2260
# --- translated method: test2260 ---
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction0.polynomialDerivative()
polynomialFunction3 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction3.derivative()
polynomialFunction4 = polynomialFunction1.multiply(polynomialFunction2)
polynomialFunction5 = polynomialFunction1.add(polynomialFunction3)
double0 = brentSolver0.solve((-101.05907), 872.33817827, 326.74)
double1 = brentSolver0.solve((-3222.294379211836), 461.726133)

# Test 2219
# --- translated method: test2219 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[1] = 259.08838858
doubleArray0[2] = (-3272.01793746763)
doubleArray0[3] = 441.439546525061
doubleArray0[4] = 0.0
doubleArray0[5] = (-1525.306)
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver(polynomialFunction0)
brentSolver1 = BrentSolver(univariateRealFunction0)
double0 = brentSolver1.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3272.01793746763), 441.439546525061, (-1525.306))

# Test 2116
# --- translated method: test2116 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[1] = 259.08838858
doubleArray0[2] = (-3272.01793746763)
doubleArray0[3] = 441.439546525061
doubleArray0[4] = 0.0
doubleArray0[5] = (-1525.306)
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver(polynomialFunction0)
brentSolver1 = BrentSolver(univariateRealFunction0)
double0 = brentSolver1.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3272.01793746763), 441.439546525061, (-1464.75729))

# Test 10671
# --- translated method: test10671 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.subtract(polynomialFunction0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction0)
double0 = (-2300.9273136263328)
double1 = 0.0
double2 = brentSolver0.solve((-2300.9273136263328), 0.0, (-499.29787962399))

# Test 29890
# --- translated method: test29890 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver(univariateRealFunction0)
double0 = 0.0
double1 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3115.246896380987), 443.606, 0.0)
polynomialFunction1 = polynomialFunction0.polynomialDerivative()
univariateRealFunction1 = polynomialFunction0.derivative()
double2 = brentSolver0.solve((-3115.246896380987), 0.0, (-8.82879093050122E-4))
double3 = brentSolver0.solve((-1184.420136655206), 443.606)

# Test 25817
# --- translated method: test25817 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[2] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver(univariateRealFunction0)
double0 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3115.246896380987), 443.606, 0.0)
double1 = brentSolver0.solve((-3115.246896380987), 0.0, (-8.82879093050122E-4))
double2 = brentSolver0.solve((-1184.420136655206), 443.606)

# Test 7356
# --- translated method: test7356 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[3] = 441.439546525061
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction1.subtract(polynomialFunction0)
double0 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1894.9049), 1.0, (-1.8658300300107136E-12))
polynomialFunction3 = PolynomialFunction(doubleArray0)
double1 = polynomialFunction3.value(1.0)
double2 = brentSolver0.solve((-1.8658300300107136E-12), 3471.956054580101, 0.8546973571015144)

# Test 6204
# --- translated method: test6204 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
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
double3 = brentSolver1.solve(JObject(polynomialFunction5, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 1.5, 2974.45, 1401.7774482978527)

# Test 1361
# --- translated method: test1361 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
double0 = 0.0
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver(univariateRealFunction0)
double1 = brentSolver0.solve(0.0, 3100.38, 0.31606348069585694)

# Test 15794
# --- translated method: test15794 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.polynomialDerivative()
polynomialFunction2 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction2.derivative()
polynomialFunction3 = polynomialFunction2.subtract(polynomialFunction0)
polynomialFunction4 = PolynomialFunction(doubleArray0)
double0 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 46.4527446)

# Test 15336
# --- translated method: test15336 ---
brentSolver0 = BrentSolver()
brentSolver0.result = (-430.8842)
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
double0 = 46.4527446
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.polynomialDerivative()
polynomialFunction2 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction2.derivative()
polynomialFunction3 = polynomialFunction2.subtract(polynomialFunction0)
polynomialFunction4 = PolynomialFunction(doubleArray0)
double1 = 124.3422662275
double2 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 46.4527446)

# Test 10098
# --- translated method: test10098 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
double0 = 46.4527446
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.polynomialDerivative()
polynomialFunction2 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction2.derivative()
polynomialFunction3 = polynomialFunction2.subtract(polynomialFunction0)
polynomialFunction4 = PolynomialFunction(doubleArray0)
double1 = 124.3422662275
double2 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 46.4527446)

# Test 1250
# --- translated method: test1250 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = 2864.20385
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
doubleArray1 = JArrayJObject((6), JClass("JDouble"))
doubleArray1[0] = 638.8
doubleArray1[1] = 2864.20385
doubleArray1[2] = 638.8
doubleArray1[3] = 41.4391
doubleArray1[4] = 638.8
doubleArray1[5] = 2864.20385
polynomialFunction1 = PolynomialFunction(doubleArray1)
double0 = brentSolver0.solve(univariateRealFunction0, 41.4391, 2864.20385)

# Test 38088
# --- translated method: test38088 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = 1.5
doubleArray0[1] = (-1.0)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver1 = BrentSolver()
double0 = brentSolver1.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 1.5)
double1 = brentSolver0.functionValueAccuracy
brentSolver1.setFunctionValueAccuracy(1.0)
double2 = brentSolver1.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2033.51183928), 1.0)
brentSolver2 = BrentSolver()
double3 = brentSolver2.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-101.2245173), 1.5)

# Test 37881
# --- translated method: test37881 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[4] = 0.0
doubleArray0[2] = Double.NaN
doubleArray0[3] = (-2250.50750843008)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
double0 = brentSolver0.solve((-2250.50750843008), 5.052089691162109E-4, 0.0)
brentSolver0.resetRelativeAccuracy()
double1 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0, 5.052089691162109E-4)

# Test 29955
# --- translated method: test29955 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[4] = 0.0
doubleArray0[2] = Double.NaN
doubleArray0[3] = (-2250.50750843008)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
double0 = brentSolver0.solve((-2250.50750843008), 5.052089691162109E-4, 0.0)
double1 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0, 5.052089691162109E-4)

# Test 35153
# --- translated method: test35153 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[4] = 0.0
doubleArray0[2] = Double.NaN
doubleArray0[3] = (-2250.50750843008)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
double0 = brentSolver0.solve((-2250.50750843008), 5.052089691162109E-4, 0.0)
double1 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0, 5.052089691162109E-4)

# Test 25006
# --- translated method: test25006 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
double0 = (-1.0)
doubleArray0[1] = (-1.0)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver()
brentSolver1 = BrentSolver(polynomialFunction0)
double1 = brentSolver1.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3390.68), 3025.87)

# Test 2392
# --- translated method: test2392 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 1.0E-14
doubleArray0[2] = Double.NaN
doubleArray0[3] = (-2250.50750843008)
doubleArray0[2] = 1.0E-15
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = JObject(polynomialFunction0.derivative(), JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))
double0 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2250.50750843008), 0.0)

# Test 1184
# --- translated method: test1184 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 2.0
doubleArray0[2] = Double.NaN
doubleArray0[3] = (-2250.50750843008)
doubleArray0[2] = 1.0E-15
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = JObject(polynomialFunction0.derivative(), JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))
double0 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2250.50750843008), 0.0)

# Test 50
# --- translated method: test50 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 0.0
doubleArray0[1] = 2.0
doubleArray0[2] = Double.NaN
doubleArray0[3] = (-2250.50750843008)
doubleArray0[4] = 1.0E-15
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
double0 = brentSolver0.solve(univariateRealFunction0, (-2250.50750843008), 0.0)

# Test 27118
# --- translated method: test27118 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[2] = (-7.918630345009635)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
double0 = (-83.3)
double1 = (-5.164576194777119E-30)
double2 = brentSolver0.solve((-83.3), (-5.164576194777119E-30))

# Test 26705
# --- translated method: test26705 ---
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[2] = (-7.918630345009635)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
double0 = (-5.164576194777119E-30)
double1 = brentSolver0.solve((-83.3), (-5.164576194777119E-30))

# Test 9839
# --- translated method: test9839 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 4.644511712164702
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction1.polynomialDerivative()
polynomialFunction3 = polynomialFunction1.subtract(polynomialFunction0)
univariateRealFunction0 = polynomialFunction2.derivative()
polynomialFunction4 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction4)
double0 = (-840.4791593696)
double1 = brentSolver0.solve(JObject(polynomialFunction2, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-840.4791593696), 4.644511712164702)

# Test 1354
# --- translated method: test1354 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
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
double1 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-703.6921231213), 363.11740906019, 0.0)

# Test 276
# --- translated method: test276 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[0] = 1.5
doubleArray0[1] = 0.0
doubleArray0[2] = 1532.691700067
doubleArray0[3] = 105.253510308881
doubleArray0[4] = Double.NaN
doubleArray0[5] = 2.0
doubleArray0[6] = 0.5
doubleArray0[7] = 1657.164009391
doubleArray0[8] = 67.46666713049774
polynomialFunctionArray0 = JArray(JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))(8)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction0.add(polynomialFunction1)
polynomialFunctionArray0[0] = polynomialFunction0
polynomialFunction3 = PolynomialFunction(doubleArray0)
polynomialFunctionArray0[1] = polynomialFunction3
brentSolver0 = BrentSolver(polynomialFunction1)
double0 = brentSolver0.solve(JObject(polynomialFunction1, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2930.0089), 1532.691700067)

# Test 3159
# --- translated method: test3159 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = 2441.5480262069113
doubleArray0[1] = (-2016.156127904)
doubleArray0[2] = 0.0
doubleArray0[3] = (-1050.202495841686)
polynomialFunction0 = PolynomialFunction(doubleArray0)
string0 = polynomialFunction0.toString()
double0 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-2893.704365225468), 2441.5480262069113, 1.0)

# Test 1516
# --- translated method: test1516 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArrayJObject((16), JClass("JDouble"))
doubleArray0[3] = 0.0
doubleArray0[2] = 0.0
doubleArray0[3] = 0.0
doubleArray0[5] = (-1050.202495841686)
doubleArray0[6] = 0.5
doubleArray0[8] = 0.0
polynomialFunction0 = PolynomialFunction(doubleArray0)
string0 = polynomialFunction0.toString()
double0 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0, 1.0, 0.5)

# Test 103
# --- translated method: test103 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[0] = 0.5
doubleArray0[1] = 0.0
doubleArray0[2] = 0.0
doubleArray0[3] = 0.0
doubleArray0[4] = 0.0
doubleArray0[5] = (-1050.202495841686)
double0 = 0.5
doubleArray0[6] = 0.5
doubleArray0[7] = (-3062.5)
doubleArray0[8] = 0.0
polynomialFunction0 = PolynomialFunction(doubleArray0)
string0 = polynomialFunction0.toString()
double1 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), 0.0, 1.0, 0.5)

# Test 963
# --- translated method: test963 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[2] = (-7.918630345009635)
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver(univariateRealFunction0)
double0 = 4693.0
polynomialFunction1 = PolynomialFunction(doubleArray0)
polynomialFunction2 = polynomialFunction1.add(polynomialFunction0)
double1 = brentSolver0.solve(univariateRealFunction0, (-1104.4267655933), 0.0, (-493.5402826))

# Test 20284
# --- translated method: test20284 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = 1.0E-6
doubleArray0[1] = 1.0E-6
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
double0 = brentSolver0.solve((-1.0), 0.24999974999999997, 1.0E-6)

# Test 20212
# --- translated method: test20212 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[3] = (-1881.961763690158)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver1 = BrentSolver(polynomialFunction0)
polynomialFunction1 = polynomialFunction0.polynomialDerivative()
double0 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-818.96987969), 0.0, (-1.4067227880332211E-6))

# Test 9936
# --- translated method: test9936 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = 1.0E-6
doubleArray0[1] = (-978.607165372)
doubleArray0[0] = 653.907470163
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
double0 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-978.607165372), 4176.765264207061, 0.0)

# Test 2358
# --- translated method: test2358 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = 1773.82434582087
doubleArray0[1] = 14.374143780363175
polynomialFunctionLagrangeForm0 = PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0)
brentSolver0 = BrentSolver(polynomialFunctionLagrangeForm0)
brentSolver0.result = 1773.82434582087
brentSolver0.setFunctionValueAccuracy(14.374143780363175)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.negate()
brentSolver1 = BrentSolver(polynomialFunction1)
double0 = (-1256.1173333842976)
double1 = brentSolver1.solve(JObject(polynomialFunctionLagrangeForm0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1256.1173333842976), 2103.94180189765, 2.0570019531249955)

# Test 41210
# --- translated method: test41210 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = 1447.0
doubleArray0[1] = 1447.0
doubleArray0[2] = 3235.265
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
polynomialFunction1 = JObject(polynomialFunction0.derivative(), JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))
brentSolver0.functionValue = 3235.265
polynomialFunction2 = polynomialFunction0.polynomialDerivative()
polynomialFunction3 = polynomialFunction1.multiply(polynomialFunction0)
brentSolver0.setFunctionValueAccuracy(1579.4648089295213)
double0 = polynomialFunction0.value(1447.0)
double1 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-892.535135), 2.5405490591762288E-5)

# Test 9792
# --- translated method: test9792_dup1 ---
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = 2.0
doubleArray0[1] = 449.75969
doubleArray0[2] = 2317.3631441
doubleArray0[3] = 589.74049
double0 = 98.36108974115393
doubleArray0[4] = 98.36108974115393
polynomialFunctionLagrangeForm0 = PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0)
brentSolver0 = BrentSolver(polynomialFunctionLagrangeForm0)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = polynomialFunction0.negate()
polynomialFunction2 = polynomialFunction1.add(polynomialFunction0)
polynomialFunction3 = PolynomialFunction(doubleArray0)
polynomialFunction4 = polynomialFunction2.multiply(polynomialFunction3)
string0 = polynomialFunction3.toString()
brentSolver1 = BrentSolver(polynomialFunctionLagrangeForm0)
double1 = brentSolver0.solve(0.0, 2317.3631441, 589.74049)

# Test 1885
# --- translated method: test1885 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[0] = 1693.0910880183
doubleArray0[2] = (-1.0)
doubleArray0[2] = Double.POSITIVE_INFINITY
doubleArray0[3] = (-1438.245)
doubleArray0[4] = (-1261.24694676256)
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver1 = BrentSolver(univariateRealFunction0)
double0 = brentSolver1.functionValueAccuracy
double1 = brentSolver1.solve((-1261.24694676256), 583.1067343094)

# Test 24257
# --- translated method: test24257 ---
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
double0 = 2.0
doubleArray0[1] = 0.0
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
univariateRealFunction0 = polynomialFunction0.derivative()
string0 = polynomialFunction0.toString()
double1 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-724.0854267464978), 2.0)

# Test 22356
# --- translated method: test22356 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[0] = 1264.2952661354434
doubleArray0[1] = (-1.0)
doubleArray0[2] = 1264.2952661354434
doubleArray0[3] = (-1.0)
doubleArray0[4] = 1264.2952661354434
double0 = Double.POSITIVE_INFINITY
doubleArray0[5] = Double.POSITIVE_INFINITY
doubleArray0[6] = Double.POSITIVE_INFINITY
doubleArray0[7] = (-1.0)
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver(polynomialFunction0)
double1 = (-1.0E-15)
double2 = brentSolver0.solve((-2134.90374), 7.040807747660408, (-1.0E-15))

# Test 25475
# --- translated method: test25475 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
double0 = 1737.4
doubleArray0[0] = 1737.4
doubleArray0[1] = 1102.68959
double1 = (-485.551418193939)
doubleArray0[2] = (-485.551418193939)
doubleArray0[3] = Double.NaN
doubleArray0[4] = 2808.901
doubleArray0[5] = 2614.0297999422
doubleArray0[6] = 1808.600083205
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver1 = BrentSolver(polynomialFunction0)
univariateRealFunction0 = polynomialFunction0.derivative()
string0 = polynomialFunction0.toString()
double2 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-485.551418193939), (-2.913582422839982E-15))

# Test 17352
# --- translated method: test17352 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[3] = 0.4872389046958815
doubleArray0[4] = (-1509.7887872727342)
doubleArray0[5] = (-2574.6479071083713)
double0 = 1.0E-14
doubleArray0[7] = 1.0E-14
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver(polynomialFunction0)
brentSolver1 = BrentSolver(polynomialFunction0)
brentSolver1.setRelativeAccuracy((-1509.7887872727342))
double1 = brentSolver1.solve((-1509.7887872727342), 2.2061159488476705E-7)

# Test 25776
# --- translated method: test25776 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
double0 = 1737.4
doubleArray0[0] = 1737.4
doubleArray0[1] = 1102.68959
doubleArray0[2] = (-485.551418193939)
doubleArray0[3] = Double.NaN
doubleArray0[4] = 2808.901
doubleArray0[5] = 2614.0297999422
doubleArray0[6] = 1808.600083205
polynomialFunction0 = PolynomialFunction(doubleArray0)
brentSolver1 = BrentSolver(polynomialFunction0)
univariateRealFunction0 = polynomialFunction0.derivative()
string0 = polynomialFunction0.toString()
double1 = (-2.913582422839982E-15)
double2 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-485.551418193939), (-2.913582422839982E-15))

# Test 2215
# --- translated method: test2215 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
double0 = (-4.9274915674343216E-9)
doubleArray0[0] = (-4.9274915674343216E-9)
doubleArray0[1] = (-3201.524392787)
doubleArray0[2] = 2844.84562
doubleArray0[3] = 3164.3233848393056
double1 = 1713.796324
doubleArray0[4] = 1713.796324
double2 = 3159.4097455360156
doubleArray0[5] = 3159.4097455360156
polynomialFunctionLagrangeForm0 = PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0)
brentSolver0 = BrentSolver(polynomialFunctionLagrangeForm0)
brentSolver0.functionValue = 551.156167228241
double3 = brentSolver0.solve(JObject(polynomialFunctionLagrangeForm0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-3201.524392787), 3159.4097455360156)

# Test 34111
# --- translated method: test34111 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
double0 = 2117.81897978482
doubleArray0[0] = 2117.81897978482
brentSolver0.setFunctionValueAccuracy(2117.81897978482)
doubleArray0[1] = (-2516.7588188283)
polynomialFunctionLagrangeForm0 = PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0)
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = JObject(polynomialFunction0.derivative(), JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))
polynomialFunction2 = JObject(polynomialFunction1.derivative(), JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))
brentSolver1 = BrentSolver(polynomialFunction1)
boolean0 = brentSolver1.resultComputed
brentSolver0.resultComputed = False
double1 = brentSolver0.solve_original(polynomialFunction0, (-2516.7588188283), 1.3248168815711856, (-537.2622531407))
brentSolver0.setResult(2117.81897978482, 2.0, 32)
double2 = brentSolver1.solve(JObject(polynomialFunctionLagrangeForm0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1216.4255902420687), 77.3659668, 1.5)

# Test 48927
# --- translated method: test48927 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[1] = 0.006396054202468804
doubleArray0[2] = 0.006396054202468804
polynomialFunction0 = PolynomialFunction(doubleArray0)
double0 = polynomialFunction0.value(1959.258052474)
double1 = polynomialFunction0.value(0.006396054202468804)
polynomialFunction1 = JObject(polynomialFunction0.derivative(), JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))
polynomialFunction2 = PolynomialFunction(doubleArray0)
polynomialFunction3 = polynomialFunction1.multiply(polynomialFunction2)
polynomialFunction4 = PolynomialFunction(doubleArray0)
brentSolver0 = BrentSolver()
double2 = polynomialFunction4.value((-1186.3690601))
polynomialFunction5 = polynomialFunction4.polynomialDerivative()
double3 = brentSolver0.solve(JObject(polynomialFunction4, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1186.3690601), 982.234269757, 0.0)

# Test 1779
# --- translated method: test1779 ---
doubleArray0 = JArrayJObject((9), JClass("JDouble"))
doubleArray0[3] = 0.0
doubleArray0[4] = (-1503.2449396276334)
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
brentSolver0 = BrentSolver(univariateRealFunction0)
brentSolver1 = BrentSolver(polynomialFunction0)
double0 = brentSolver1.solve((-1503.2449396276334), 0.2512140870182291, 0.0)

# Test 10940
# --- translated method: test10940 ---
brentSolver0 = BrentSolver()
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 1.5
doubleArray0[1] = (-1095.0258160374512)
doubleArray0[2] = (-1095.0258160374512)
doubleArray0[3] = (-1095.0258160374512)
doubleArray0[4] = 2.384238882768841E-6
doubleArray0[5] = 2.384238882768841E-6
doubleArray0[6] = 2.384238882768841E-6
polynomialFunction0 = PolynomialFunction(doubleArray0)
double0 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1095.0258160374512), 1.5, 2.04867377333162E-5)

# Test 61897
# --- translated method: test61897 ---
brentSolver0 = BrentSolver()
brentSolver0.setResult((-0.9203033447265616), 1)
doubleArray0 = JArrayJObject((15), JClass("JDouble"))
doubleArray0[3] = 1.0E-15
doubleArray0[1] = 1.0E-15
doubleArray0[3] = (-487.6426175152674)
doubleArray0[4] = (-487.6426175152674)
doubleArray0[14] = 1.0E-15
polynomialFunction0 = PolynomialFunction(doubleArray0)
univariateRealFunction0 = polynomialFunction0.derivative()
boolean0 = brentSolver0.isBracketing(3044.5, (-487.6426175152674), univariateRealFunction0)
polynomialFunction1 = PolynomialFunction(doubleArray0)
brentSolver1 = BrentSolver(polynomialFunction1)
double0 = brentSolver1.solve((-487.6426175152674), Double.POSITIVE_INFINITY, 5.0E-7)

# Test 29937
# --- translated method: test29937 ---
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = (-1.942158975485625E-16)
doubleArray0[1] = (-293.27492706403)
polynomialFunctionLagrangeForm0 = PolynomialFunctionLagrangeForm(doubleArray0, doubleArray0)
brentSolver0 = BrentSolver(polynomialFunctionLagrangeForm0)
double0 = brentSolver0.solve((-1.942158975485625E-16), 2.801325064477567E37, 6.470858598960742E7)

# Test 3713
# --- translated method: test3713 ---
brentSolver0 = BrentSolver()
brentSolver0.setResult((-0.9203033447265616), 1)
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[3] = 1.0E-15
doubleArray0[1] = 1.0E-15
doubleArray0[3] = (-487.6426175152674)
doubleArray0[4] = (-487.6426175152674)
doubleArray0[5] = 1.0E-15
doubleArray0[6] = 1.0E-15
polynomialFunction0 = PolynomialFunction(doubleArray0)
polynomialFunction1 = JObject(polynomialFunction0.derivative(), JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))
doubleArray1 = JArrayJObject((7), JClass("JDouble"))
polynomialFunction2 = polynomialFunction0.polynomialDerivative()
doubleArray1[0] = 1.0E-15
polynomialFunction3 = polynomialFunction2.multiply(polynomialFunction0)
doubleArray1[3] = 1.0E-15
doubleArray1[2] = 0.0
string0 = polynomialFunction0.toString()
doubleArray1[3] = 1.0E-15
polynomialFunction4 = polynomialFunction2.negate()
polynomialFunction5 = JObject(polynomialFunction2.derivative(), JClass("org.apache.commons.math.analysis.polynomials.PolynomialFunction"))
double0 = polynomialFunction1.value(1.0E-15)
double1 = brentSolver0.solve_original(polynomialFunction2, 1.0E-15, 1581.8, 1.0E-6)
polynomialFunction6 = polynomialFunction2.multiply(polynomialFunction1)
double2 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-177.0), 1.0E-15, (-85.3))

# Test 12255
# --- translated method: test12255 ---
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[2] = 0.5
polynomialFunction0 = PolynomialFunction(doubleArray0)
double0 = polynomialFunction0.value(0.5)
brentSolver0 = BrentSolver(polynomialFunction0)
double1 = brentSolver0.solve(JObject(polynomialFunction0, JClass("org.apache.commons.math.analysis.UnivariateRealFunction")), (-1.0), 1.0E-15)
