# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_58\FailingTests.java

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
from java.util.stream import LongStream
from org.apache.commons.math.analysis import ParametricUnivariateRealFunction
from org.apache.commons.math.analysis.function import Gaussian
from org.apache.commons.math.analysis.function import HarmonicOscillator
from org.apache.commons.math.linear import Array2DRowRealMatrix
from org.apache.commons.math.linear import BlockRealMatrix
from org.apache.commons.math.linear import OpenMapRealMatrix
from org.apache.commons.math.linear import RealMatrix
from org.apache.commons.math.optimization import DifferentiableMultivariateVectorialOptimizer
from org.apache.commons.math.optimization import MultiStartDifferentiableMultivariateVectorialOptimizer
from org.apache.commons.math.optimization.fitting import GaussianFitter
from org.apache.commons.math.optimization.fitting import WeightedObservedPoint
from org.apache.commons.math.random import CorrelatedRandomVectorGenerator
from org.apache.commons.math.random import GaussianRandomGenerator
from org.apache.commons.math.random import JDKRandomGenerator
from org.apache.commons.math.random import MersenneTwister
from org.apache.commons.math.random import NormalizedRandomGenerator
from org.apache.commons.math.random import RandomAdaptor
from org.apache.commons.math.random import RandomGenerator
from org.apache.commons.math.random import RandomVectorGenerator
from org.apache.commons.math.random import UncorrelatedRandomVectorGenerator
from org.apache.commons.math.random import UniformRandomGenerator
from org.apache.commons.math.random import UnitSphereRandomVectorGenerator
from org.apache.commons.math.random import Well1024a
from org.apache.commons.math.random import Well19937a
from org.apache.commons.math.random import Well19937c
from org.apache.commons.math.random import Well44497a
from org.apache.commons.math.random import Well44497b
from org.apache.commons.math.random import Well512a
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

# Test 2742
# --- translated method: test2742 ---
differentiableMultivariateVectorialOptimizer0 = None
double0 = (-103.63958)
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
double1 = (-646.78145)
gaussianFitter0.addObservedPoint((-103.63958), (-2168.306340483), (-646.78145))
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(3)
weightedObservedPoint0 = WeightedObservedPoint(879.062, 9.0, (-909.71073299693))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-619.4114560889717), (-909.71073299693), 879.062)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(879.062, (-619.4114560889717), (-808.1615))
weightedObservedPointArray0[2] = weightedObservedPoint2
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
gaussianFitter0.fit(doubleArray0)

# Test 1107
# --- translated method: test1107 ---
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
gaussianFitter0.addObservedPoint((-103.63958), (-2168.306340483), (-646.78145))
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(3)
weightedObservedPoint0 = WeightedObservedPoint(879.062, 9.0, (-909.71073299693))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-619.4114560889717), (-909.71073299693), 879.062)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(879.062, (-619.4114560889717), (-808.1615))
weightedObservedPointArray0[2] = weightedObservedPoint2
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
gaussianFitter0.fit(doubleArray0)

# Test 3198
# --- translated method: test3198 ---
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
weightedObservedPoint0 = WeightedObservedPoint((-1055.1189249561), 1.0, 12.0)
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(9)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPointArray0[1] = weightedObservedPoint0
weightedObservedPointArray0[2] = weightedObservedPoint0
weightedObservedPointArray0[3] = weightedObservedPoint0
weightedObservedPointArray0[4] = weightedObservedPoint0
weightedObservedPointArray0[5] = weightedObservedPoint0
weightedObservedPointArray0[6] = weightedObservedPoint0
weightedObservedPointArray0[7] = weightedObservedPoint0
weightedObservedPointArray0[8] = weightedObservedPoint0
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
weightedObservedPoint1 = WeightedObservedPoint(4455.0, 2235.0423292785, 1.125)
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2701
# --- translated method: test2701 ---
weightedObservedPoint0 = WeightedObservedPoint(0.0, 946.57041227911, 946.57041227911)
weightedObservedPoint1 = WeightedObservedPoint(2272.2596, 2272.2596, 2272.2596)
weightedObservedPoint2 = WeightedObservedPoint(1692.34, 1692.34, 0.0)
weightedObservedPoint3 = WeightedObservedPoint(0.0, 0.0, 1692.34)
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(8)
weightedObservedPointArray0[0] = weightedObservedPoint3
weightedObservedPointArray0[1] = weightedObservedPoint0
weightedObservedPointArray0[2] = weightedObservedPoint0
weightedObservedPointArray0[3] = weightedObservedPoint0
weightedObservedPointArray0[4] = weightedObservedPoint0
weightedObservedPointArray0[5] = weightedObservedPoint2
weightedObservedPointArray0[6] = weightedObservedPoint2
weightedObservedPointArray0[7] = weightedObservedPoint2
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
weightedObservedPoint4 = WeightedObservedPoint(2272.2596, 1.0, (-2247.26))
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 1522
# --- translated method: test1522 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(7)
weightedObservedPoint0 = WeightedObservedPoint(769.36785796863, 0.0, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 0.0, 2108.351713)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPointArray0[3] = weightedObservedPoint1
weightedObservedPoint3 = WeightedObservedPoint((-1534.50651302), Double.NEGATIVE_INFINITY, 0.0)
weightedObservedPointArray0[4] = weightedObservedPoint3
weightedObservedPointArray0[5] = weightedObservedPoint2
weightedObservedPoint4 = WeightedObservedPoint(0.0, (-516.6983867276), 0.0)
weightedObservedPointArray0[6] = weightedObservedPoint4
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray3 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 1733
# --- translated method: test1733 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(7)
weightedObservedPoint0 = WeightedObservedPoint(769.36785796863, 0.0, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 0.0, 2108.351713)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPointArray0[3] = weightedObservedPoint1
weightedObservedPoint3 = WeightedObservedPoint((-1534.50651302), 0.0, 0.0)
weightedObservedPointArray0[4] = weightedObservedPoint3
weightedObservedPointArray0[5] = weightedObservedPoint2
weightedObservedPoint4 = WeightedObservedPoint(0.0, (-516.6983867276), 0.0)
weightedObservedPointArray0[6] = weightedObservedPoint4
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray3 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 1470
# --- translated method: test1470 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(4)
weightedObservedPoint0 = WeightedObservedPoint(2006.8404198, 2006.8404198, 2006.8404198)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(2006.8404198, 2006.8404198, (-4937.3))
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint((-2205.8245819512003), (-2205.8245819512003), 2.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, 0.0, 6.283185307179586)
weightedObservedPointArray0[3] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray1 = gaussianFitter_ParameterGuesser1.guess()
doubleArray2 = gaussianFitter_ParameterGuesser1.guess()
gaussianFitter_ParameterGuesser2 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2152
# --- translated method: test2152 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(3)
weightedObservedPoint0 = WeightedObservedPoint(Double.NEGATIVE_INFINITY, (-112.5625), (-112.5625))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(Double.NEGATIVE_INFINITY, (-112.5625), 1.1102230246251565E-14)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(1766.6877233991152, 0.0, (-2247.26))
weightedObservedPointArray0[2] = weightedObservedPoint2
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 311
# --- translated method: test311 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(7)
weightedObservedPoint0 = WeightedObservedPoint(2.0, 1235.645216016, 2.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(2.0, 0.0, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(734.05593611855, 1235.645216016, 1235.645216016)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-818.4489248), 83.813138548096, 2910.21044781999)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(1354.05, 1.0E-12, 0.0)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(83.813138548096, Double.NEGATIVE_INFINITY, 1354.05)
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPoint6 = WeightedObservedPoint(4.034, (-818.4489248), 1012.6131467)
weightedObservedPointArray0[6] = weightedObservedPoint6
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3781
# --- translated method: test3781 ---
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
harmonicOscillator_Parametric0 = Parametric()
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = JDouble(2737)
doubleArray0[1] = JDouble(2737)
weightedObservedPoint0 = WeightedObservedPoint(1872.7, 2737.0, 1847.34)
weightedObservedPoint1 = WeightedObservedPoint(2737, 420.6328752499, 2737)
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(9)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPointArray0[1] = weightedObservedPoint0
weightedObservedPointArray0[2] = weightedObservedPoint1
weightedObservedPointArray0[3] = weightedObservedPoint0
weightedObservedPointArray0[4] = weightedObservedPoint1
weightedObservedPointArray0[5] = weightedObservedPoint0
weightedObservedPointArray0[6] = weightedObservedPoint1
weightedObservedPointArray0[7] = weightedObservedPoint0
weightedObservedPointArray0[8] = weightedObservedPoint0
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter1 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter1.fit()

# Test 2510
# --- translated method: test2510 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-28.91312658929959), (-28.91312658929959), 15.9129)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPointArray0[2] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(3804.0, 1872.7, 15.912907005482)
weightedObservedPointArray0[3] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, 3804.0, 0.0)
weightedObservedPointArray0[4] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 4399
# --- translated method: test4399 ---
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
harmonicOscillator_Parametric0 = Parametric()
doubleArray0 = JArrayJObject((6), JClass("JDouble"))
doubleArray0[0] = JDouble(524)
doubleArray0[1] = JDouble(524)
weightedObservedPoint0 = WeightedObservedPoint(1872.7, 524.0, 1847.34)
weightedObservedPoint1 = WeightedObservedPoint(524, 420.6328752499, 524)
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(9)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPointArray0[1] = weightedObservedPoint0
weightedObservedPointArray0[2] = weightedObservedPoint1
weightedObservedPointArray0[3] = weightedObservedPoint0
weightedObservedPointArray0[4] = weightedObservedPoint1
weightedObservedPointArray0[5] = weightedObservedPoint0
weightedObservedPointArray0[6] = weightedObservedPoint1
weightedObservedPointArray0[7] = weightedObservedPoint0
weightedObservedPointArray0[8] = weightedObservedPoint0
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter1 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter1.fit()

# Test 3960
# --- translated method: test3960 ---
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
weightedObservedPoint0 = WeightedObservedPoint(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(8)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPointArray0[1] = weightedObservedPoint0
weightedObservedPointArray0[2] = weightedObservedPoint0
weightedObservedPointArray0[3] = weightedObservedPoint0
weightedObservedPointArray0[4] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(77.093, (-703.0), 77.093)
weightedObservedPointArray0[5] = weightedObservedPoint1
weightedObservedPointArray0[6] = weightedObservedPoint0
weightedObservedPointArray0[7] = weightedObservedPoint0
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2538
# --- translated method: test2538 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 0.0, 15.912907005482)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPointArray0[2] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(15.912907005482, 1872.7, 15.912907005482)
weightedObservedPointArray0[3] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[4] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 1873
# --- translated method: test1873 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(3)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 2746.6450974187, (-771.0821108481726))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, (-771.0821108481726), 2746.6450974187)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint((-1669.1), (-771.0821108481726), 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 4045
# --- translated method: test4045 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(3)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 2746.6450974187, (-771.0821108481726))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, (-771.0821108481726), 2746.6450974187)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint((-1669.1), (-771.0821108481726), 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint0
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 4479
# --- translated method: test4479 ---
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
harmonicOscillator_Parametric0 = Parametric()
doubleArray0 = JArrayJObject((5), JClass("JDouble"))
doubleArray0[0] = JDouble(2737)
doubleArray0[1] = JDouble(2737)
weightedObservedPoint0 = WeightedObservedPoint(1872.7, 2737.0, 1847.34)
weightedObservedPoint1 = WeightedObservedPoint(2737, 420.6328752499, 2737)
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(9)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPointArray0[1] = weightedObservedPoint0
weightedObservedPointArray0[2] = weightedObservedPoint1
weightedObservedPointArray0[3] = weightedObservedPoint0
weightedObservedPointArray0[4] = weightedObservedPoint1
weightedObservedPointArray0[5] = weightedObservedPoint0
weightedObservedPointArray0[6] = weightedObservedPoint1
weightedObservedPointArray0[7] = weightedObservedPoint0
weightedObservedPointArray0[8] = weightedObservedPoint0
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter1 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter1.fit()

# Test 311
# --- translated method: test311_dup1 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(3)
weightedObservedPoint0 = WeightedObservedPoint(1895.551, 1895.551, 2244.22670176435)
double0 = (-2622.8644)
weightedObservedPoint1 = WeightedObservedPoint(2244.22670176435, (-2622.8644), 811.21780558716)
double1 = 0.0
double2 = 259.2285722
double3 = 7.956453502741
weightedObservedPoint2 = WeightedObservedPoint(259.2285722, 0.0, 7.956453502741)
weightedObservedPointArray1 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(3)
weightedObservedPointArray1[0] = weightedObservedPoint1
weightedObservedPointArray1[1] = weightedObservedPoint0
weightedObservedPointArray1[2] = weightedObservedPoint1
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray1)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
gaussianFitter0.fit(doubleArray1)

# Test 2008
# --- translated method: test2008 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(9)
weightedObservedPoint0 = WeightedObservedPoint(3764.94024765886, 3764.94024765886, 3764.94024765886)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-1455.0), (-1455.0), (-440.187794393726))
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(2912.8353, (-1159.8326368823), (-1159.8326368823))
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(3764.94024765886, (-440.187794393726), 1075.56)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(0.0, 2912.8353, (-1.0))
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(3764.94024765886, 706.98531148, Double.POSITIVE_INFINITY)
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPoint6 = WeightedObservedPoint((-440.187794393726), (-1159.8326368823), (-1455.0))
weightedObservedPointArray0[6] = weightedObservedPoint6
weightedObservedPoint7 = WeightedObservedPoint((-440.187794393726), (-440.187794393726), 2636.9882)
weightedObservedPointArray0[7] = weightedObservedPoint7
weightedObservedPoint8 = WeightedObservedPoint(1075.56, (-1159.8326368823), 0.0)
weightedObservedPointArray0[8] = weightedObservedPoint8
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
gaussianFitter0.addObservedPoint(weightedObservedPoint5)
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 1 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2525
# --- translated method: test2525 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(4)
weightedObservedPoint0 = WeightedObservedPoint((-385.120020723), (-385.120020723), 0.6299605249474366)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-1832.74619), (-33.47044571), 0.6299605249474366)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(1.0, 1834.0, (-33.47044571))
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.6299605249474366, 4348.834854245, 2636.9882)
weightedObservedPointArray0[3] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2839
# --- translated method: test2839 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(4)
weightedObservedPoint0 = WeightedObservedPoint((-5.520728202671479), (-5.520728202671479), (-5.520728202671479))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-5.520728202671479), 193.13, 1473.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 1149.0537, 1149.0537)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(193.13, 0.0, Double.NaN)
weightedObservedPointArray0[3] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2321
# --- translated method: test2321 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(8)
weightedObservedPoint0 = WeightedObservedPoint(525.8677, 525.8677, 525.8677)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(2.0, 3160.42302572, 3160.42302572)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(3160.42302572, 0.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(1652.57745852568, 573.4543, 1652.57745852568)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(818.679, Double.NEGATIVE_INFINITY, 1.9699272335463627E-8)
weightedObservedPoint5 = WeightedObservedPoint(573.4543, Double.POSITIVE_INFINITY, 0.0)
weightedObservedPointArray1 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(6)
weightedObservedPointArray1[0] = weightedObservedPoint3
weightedObservedPointArray1[1] = weightedObservedPoint2
weightedObservedPointArray1[2] = weightedObservedPoint2
weightedObservedPointArray1[3] = weightedObservedPoint4
weightedObservedPointArray1[4] = weightedObservedPoint4
weightedObservedPointArray1[5] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray1)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray1)
doubleArray1 = gaussianFitter_ParameterGuesser1.guess()
differentiableMultivariateVectorialOptimizer0 = None
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2001
# --- translated method: test2001 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(8)
weightedObservedPoint0 = WeightedObservedPoint((-590.4357376058371), 0.0, 1566.42623711)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(1566.42623711, (-930.3181541043512), (-1796.9707718))
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint((-2164.0), (-590.4357376058371), (-590.4357376058371))
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-2164.0), 1566.42623711, 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(1566.42623711, 0.0, (-590.4357376058371))
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(1566.42623711, (-590.4357376058371), 1292.577327373)
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPoint6 = WeightedObservedPoint((-310.0), 0.0, (-590.4357376058371))
weightedObservedPointArray0[6] = weightedObservedPoint6
weightedObservedPoint7 = WeightedObservedPoint(0.0, 1566.42623711, 2667.59434)
weightedObservedPointArray0[7] = weightedObservedPoint7
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
gaussianFitter0.addObservedPoint(weightedObservedPoint5)
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 1 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 1390
# --- translated method: test1390 ---
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
weightedObservedPoint0 = WeightedObservedPoint((-2629.74950099), (-1364.88), (-33.47044571))
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(7)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPointArray0[1] = weightedObservedPoint0
weightedObservedPointArray0[2] = weightedObservedPoint0
weightedObservedPointArray0[3] = weightedObservedPoint0
weightedObservedPointArray0[4] = weightedObservedPoint0
weightedObservedPointArray0[5] = weightedObservedPoint0
weightedObservedPointArray0[6] = weightedObservedPoint0
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter1 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 94
# --- translated method: test94 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(3)
weightedObservedPoint0 = WeightedObservedPoint((-153.95329474643), (-102.65), (-153.95329474643))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(Double.NEGATIVE_INFINITY, Double.NEGATIVE_INFINITY, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, (-420.139), (-102.65))
weightedObservedPointArray0[2] = weightedObservedPoint2
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
doubleArray3 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
weightedObservedPointArray1 = gaussianFitter0.getObservations()
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 42
# --- translated method: test42 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(6)
weightedObservedPoint0 = WeightedObservedPoint((-1.0), (-1.0), (-1.0))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-1.0), (-1.0), (-2308.15))
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint((-2308.15), (-2308.15), (-3678.97853))
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-2308.15), (-1.0), (-2308.15))
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint((-3351.0), (-489.838860288), 1.0)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(1700.9466491455714, 1.0, 6.283185307179586)
weightedObservedPointArray0[5] = weightedObservedPoint5
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser1.guess()
doubleArray3 = gaussianFitter_ParameterGuesser0.guess()
weightedObservedPointArray1 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(9)
weightedObservedPointArray1[0] = weightedObservedPoint1
weightedObservedPointArray1[1] = weightedObservedPoint5
weightedObservedPointArray1[2] = weightedObservedPoint2
weightedObservedPointArray1[3] = weightedObservedPoint1
weightedObservedPointArray1[4] = weightedObservedPoint3
weightedObservedPointArray1[5] = weightedObservedPoint2
weightedObservedPointArray1[6] = weightedObservedPoint4
weightedObservedPointArray1[7] = weightedObservedPoint5
weightedObservedPointArray1[8] = weightedObservedPoint0
gaussianFitter_ParameterGuesser2 = ParameterGuesser(weightedObservedPointArray1)
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
gaussianFitter0.fit(doubleArray3)

# Test 2447
# --- translated method: test2447 ---
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
weightedObservedPoint0 = WeightedObservedPoint((-1.0), (-1.0), (-1.0))
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(3)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-1.0), (-1.0), (-1.0))
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPointArray0[2] = weightedObservedPoint0
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
gaussianFitter0.fit(doubleArray0)

# Test 4068
# --- translated method: test4068 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
weightedObservedPoint0 = WeightedObservedPoint(0.3778550901305429, 0.3778550901305429, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.3778550901305429, 0.3778550901305429, 0.3778550901305429)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(947.461365666742, 0.3778550901305429, 947.461365666742)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-1431.34638), 947.461365666742, 1652.323712)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(1.0, (-3776.59652551985), (-3267.8408867))
weightedObservedPointArray0[4] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3925
# --- translated method: test3925 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
weightedObservedPoint0 = WeightedObservedPoint(0.3778550901305429, 0.3778550901305429, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.3778550901305429, 0.3778550901305429, 0.3778550901305429)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(947.461365666742, 0.3778550901305429, 947.461365666742)
weightedObservedPointArray0[2] = weightedObservedPoint1
weightedObservedPoint3 = WeightedObservedPoint((-1431.34638), 947.461365666742, 1652.323712)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(1.0, (-3776.59652551985), (-3267.8408867))
weightedObservedPointArray0[4] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3829
# --- translated method: test3829 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(947.461365666742, 0.0, 947.461365666742)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-1431.34638), 947.461365666742, 1652.323712)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPointArray0[4] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3119
# --- translated method: test3119 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(947.461365666742, 0.0, 947.461365666742)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-1431.34638), 947.461365666742, 1652.323712)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(1.0, (-3776.59652551985), (-3267.8408867))
weightedObservedPointArray0[4] = weightedObservedPoint4
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3061
# --- translated method: test3061 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPointArray0[2] = weightedObservedPoint0
weightedObservedPointArray0[3] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(1.0, (-3776.59652551985), (-3267.8408867))
weightedObservedPointArray0[4] = weightedObservedPoint2
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 1579
# --- translated method: test1579 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-1431.34638), 0.0, 1652.323712)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(1.0, (-3776.59652551985), (-3267.8408867))
weightedObservedPointArray0[4] = weightedObservedPoint4
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 4272
# --- translated method: test4272 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
weightedObservedPoint0 = WeightedObservedPoint(2901.8350055744, (-1597.2309), 2901.8350055744)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(1691.693191667, 0.07490822288864472, 1.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.07490822288864472, 1090.842194, (-3096.99178727737))
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-3096.99178727737), (-1228.18708), 1.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint((-451.1485453204), 1090.842194, (-3861.9116))
weightedObservedPointArray0[4] = weightedObservedPoint4
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 4067
# --- translated method: test4067 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPointArray0[2] = weightedObservedPoint0
weightedObservedPointArray0[3] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(1.0, (-3776.59652551985), (-3267.8408867))
weightedObservedPointArray0[4] = weightedObservedPoint2
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
differentiableMultivariateVectorialOptimizer0 = None
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2
# --- translated method: test2 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(4)
weightedObservedPoint0 = WeightedObservedPoint(Double.NEGATIVE_INFINITY, Double.NEGATIVE_INFINITY, Double.NEGATIVE_INFINITY)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(Double.NEGATIVE_INFINITY, Double.NEGATIVE_INFINITY, (-32.9076874636137))
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 2319.15, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-1030.47853839251), Double.NEGATIVE_INFINITY, Double.NEGATIVE_INFINITY)
weightedObservedPointArray0[3] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
gaussianFitter0.fit(doubleArray2)

# Test 3235
# --- translated method: test3235 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(6)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 648.79725, 648.79725)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 648.79725, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(Double.NEGATIVE_INFINITY, (-2491.25999565), 648.79725)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(0.0, (-48.6688595829), (-2491.25999565))
weightedObservedPointArray0[5] = weightedObservedPoint5
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser2 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser3 = ParameterGuesser(weightedObservedPointArray0)
doubleArray3 = gaussianFitter_ParameterGuesser3.guess()
gaussianFitter_ParameterGuesser4 = ParameterGuesser(weightedObservedPointArray0)
doubleArray4 = gaussianFitter_ParameterGuesser3.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
doubleArray5 = gaussianFitter_ParameterGuesser2.guess()
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3099
# --- translated method: test3099 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(6)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 648.79725, 648.79725)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 648.79725, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(Double.NEGATIVE_INFINITY, (-2491.25999565), 648.79725)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(0.0, (-48.6688595829), (-2491.25999565))
weightedObservedPointArray0[5] = weightedObservedPoint5
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser2 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser3 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser4 = ParameterGuesser(weightedObservedPointArray0)
doubleArray2 = gaussianFitter_ParameterGuesser3.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3026
# --- translated method: test3026 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(6)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 648.79725, 648.79725)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 648.79725, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(Double.NEGATIVE_INFINITY, (-2491.25999565), 648.79725)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(0.0, (-48.6688595829), (-2491.25999565))
weightedObservedPointArray0[5] = weightedObservedPoint5
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser2 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser3 = ParameterGuesser(weightedObservedPointArray0)
doubleArray2 = gaussianFitter_ParameterGuesser3.guess()
gaussianFitter_ParameterGuesser4 = ParameterGuesser(weightedObservedPointArray0)
doubleArray3 = gaussianFitter_ParameterGuesser3.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 1229
# --- translated method: test1229 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(6)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 648.79725, 648.79725)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 648.79725, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(Double.NEGATIVE_INFINITY, (-2491.25999565), 648.79725)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(0.0, (-48.6688595829), (-2491.25999565))
weightedObservedPointArray0[5] = weightedObservedPoint5
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser2 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser3 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser4 = ParameterGuesser(weightedObservedPointArray0)
doubleArray3 = gaussianFitter_ParameterGuesser3.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 1221
# --- translated method: test1221 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(6)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 648.79725, 648.79725)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 648.79725, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(Double.NEGATIVE_INFINITY, (-2491.25999565), 648.79725)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(0.0, (-48.6688595829), (-2491.25999565))
weightedObservedPointArray0[5] = weightedObservedPoint5
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser2 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser3 = ParameterGuesser(weightedObservedPointArray0)
doubleArray2 = gaussianFitter_ParameterGuesser3.guess()
gaussianFitter_ParameterGuesser4 = ParameterGuesser(weightedObservedPointArray0)
doubleArray3 = gaussianFitter_ParameterGuesser3.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
doubleArray4 = gaussianFitter_ParameterGuesser2.guess()
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 1305
# --- translated method: test1305 ---
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
gaussianFitter0.clearObservations()
weightedObservedPoint0 = WeightedObservedPoint(0.08713622391223907, 9.140260083262505E-9, 9.140260083262505E-9)
weightedObservedPoint1 = WeightedObservedPoint(0.08713622391223907, 359.6862596696413, 0.08713622391223907)
weightedObservedPoint2 = WeightedObservedPoint(0.0, 1.0E-12, (-4074.419443788))
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(9)
weightedObservedPointArray0[0] = weightedObservedPoint2
weightedObservedPointArray0[1] = weightedObservedPoint0
weightedObservedPointArray0[2] = weightedObservedPoint1
weightedObservedPointArray0[3] = weightedObservedPoint2
weightedObservedPointArray0[4] = weightedObservedPoint0
weightedObservedPointArray0[5] = weightedObservedPoint0
weightedObservedPointArray0[6] = weightedObservedPoint0
weightedObservedPointArray0[7] = weightedObservedPoint1
weightedObservedPointArray0[8] = weightedObservedPoint2
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3397
# --- translated method: test3397 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(4)
weightedObservedPoint0 = WeightedObservedPoint(1327.0, 0.0, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-620.7084839103), (-2.0), (-620.7084839103))
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 2012.8111986512, 2012.8111986512)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-620.7084839103), 2012.8111986512, 1.0E-12)
weightedObservedPointArray0[3] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
doubleArray3 = gaussianFitter_ParameterGuesser0.guess()
doubleArray4 = gaussianFitter_ParameterGuesser0.guess()
doubleArray5 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray6 = gaussianFitter_ParameterGuesser1.guess()
doubleArray7 = gaussianFitter_ParameterGuesser1.guess()
doubleArray8 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
gaussianFitter0.fit(doubleArray5)

# Test 2060
# --- translated method: test2060 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(4)
weightedObservedPoint0 = WeightedObservedPoint(1327.0, 0.0, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-620.7084839103), (-2.0), (-620.7084839103))
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 2012.8111986512, 2012.8111986512)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-620.7084839103), 2012.8111986512, 1.0E-12)
weightedObservedPointArray0[3] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
doubleArray3 = gaussianFitter_ParameterGuesser0.guess()
doubleArray4 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray5 = gaussianFitter_ParameterGuesser1.guess()
doubleArray6 = gaussianFitter_ParameterGuesser1.guess()
doubleArray7 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
gaussianFitter0.fit(doubleArray4)

# Test 3501
# --- translated method: test3501 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(4)
weightedObservedPoint0 = WeightedObservedPoint(0.7853981633974483, 0.7853981633974483, 0.7853981633974483)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.003, 0.003, 0.7853981633974483)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.003, 0.003, 0.003)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.7853981633974483, 0.003, 0.7853981633974483)
weightedObservedPointArray0[3] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2553
# --- translated method: test2553 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(6)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 648.79725, 648.79725)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 648.79725, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPointArray0[4] = weightedObservedPoint1
weightedObservedPoint4 = WeightedObservedPoint(0.0, (-48.6688595829), (-2491.25999565))
weightedObservedPointArray0[5] = weightedObservedPoint4
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser2 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser1.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 1843
# --- translated method: test1843 ---
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
gaussianFitter0.clearObservations()
weightedObservedPoint0 = WeightedObservedPoint(0.08713622391223907, 9.140260083262505E-9, 9.140260083262505E-9)
weightedObservedPoint1 = WeightedObservedPoint(0.08713622391223907, 359.6862596696413, 0.08713622391223907)
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(9)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPointArray0[1] = weightedObservedPoint0
weightedObservedPointArray0[2] = weightedObservedPoint1
weightedObservedPointArray0[3] = weightedObservedPoint1
weightedObservedPointArray0[4] = weightedObservedPoint0
weightedObservedPointArray0[5] = weightedObservedPoint0
weightedObservedPointArray0[6] = weightedObservedPoint0
weightedObservedPointArray0[7] = weightedObservedPoint1
weightedObservedPointArray0[8] = weightedObservedPoint1
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3078
# --- translated method: test3078 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(6)
weightedObservedPoint0 = WeightedObservedPoint(2.0, 2.0, 2.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-1687.021338460995), 1232.0, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 1232.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, 0.0, 2.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(0.0, (-1687.021338460995), 2.0)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(2.0, 0.4464687941976651, 0.0)
weightedObservedPointArray0[5] = weightedObservedPoint5
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
doubleArray3 = gaussianFitter_ParameterGuesser1.guess()
gaussianFitter_ParameterGuesser2 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser3 = ParameterGuesser(weightedObservedPointArray0)
doubleArray4 = gaussianFitter_ParameterGuesser1.guess()
doubleArray5 = gaussianFitter_ParameterGuesser0.guess()
weightedObservedPointArray1 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
doubleArray6 = gaussianFitter_ParameterGuesser2.guess()
weightedObservedPoint6 = WeightedObservedPoint(2.0, 0.0, 0.4464687941976651)
weightedObservedPointArray1[0] = weightedObservedPoint6
doubleArray7 = gaussianFitter_ParameterGuesser2.guess()
doubleArray8 = gaussianFitter_ParameterGuesser2.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2756
# --- translated method: test2756 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(6)
weightedObservedPoint0 = WeightedObservedPoint(2.0, 2.0, 2.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-1687.021338460995), 1232.0, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 1232.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, 0.0, 2.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(0.0, (-1687.021338460995), 2.0)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(2.0, 0.0, 0.0)
weightedObservedPointArray0[5] = weightedObservedPoint5
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser1.guess()
gaussianFitter_ParameterGuesser2 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser3 = ParameterGuesser(weightedObservedPointArray0)
doubleArray3 = gaussianFitter_ParameterGuesser1.guess()
doubleArray4 = gaussianFitter_ParameterGuesser0.guess()
doubleArray5 = gaussianFitter_ParameterGuesser2.guess()
weightedObservedPoint6 = WeightedObservedPoint(2.0, 0.0, 0.0)
doubleArray6 = gaussianFitter_ParameterGuesser2.guess()
doubleArray7 = gaussianFitter_ParameterGuesser2.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2562
# --- translated method: test2562 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(6)
weightedObservedPoint0 = WeightedObservedPoint(2.0, 2.0, 2.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-1687.021338460995), 1232.0, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 1232.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, 0.0, 2.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(0.0, (-1687.021338460995), 2.0)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(2.0, 0.0, 0.0)
weightedObservedPointArray0[5] = weightedObservedPoint5
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser1.guess()
gaussianFitter_ParameterGuesser2 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser3 = ParameterGuesser(weightedObservedPointArray0)
doubleArray3 = gaussianFitter_ParameterGuesser1.guess()
doubleArray4 = gaussianFitter_ParameterGuesser0.guess()
weightedObservedPointArray1 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
doubleArray5 = gaussianFitter_ParameterGuesser2.guess()
weightedObservedPoint6 = WeightedObservedPoint(2.0, 0.0, 0.0)
weightedObservedPointArray1[0] = weightedObservedPoint6
doubleArray6 = gaussianFitter_ParameterGuesser2.guess()
doubleArray7 = gaussianFitter_ParameterGuesser2.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2331
# --- translated method: test2331 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(6)
weightedObservedPoint0 = WeightedObservedPoint(2.0, 2.0, 2.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-1687.021338460995), 1232.0, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 1232.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, 0.0, 2.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(0.0, (-1687.021338460995), 2.0)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(2.0, 0.0, 0.0)
weightedObservedPointArray0[5] = weightedObservedPoint5
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser1.guess()
gaussianFitter_ParameterGuesser2 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser3 = ParameterGuesser(weightedObservedPointArray0)
doubleArray3 = gaussianFitter_ParameterGuesser1.guess()
doubleArray4 = gaussianFitter_ParameterGuesser0.guess()
weightedObservedPointArray1 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
weightedObservedPoint6 = WeightedObservedPoint(2.0, 0.0, 0.0)
weightedObservedPointArray1[0] = weightedObservedPoint6
doubleArray5 = gaussianFitter_ParameterGuesser2.guess()
doubleArray6 = gaussianFitter_ParameterGuesser2.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 764
# --- translated method: test764 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(6)
weightedObservedPoint0 = WeightedObservedPoint(2.0, 2.0, 2.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-1687.021338460995), 1232.0, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 1232.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, 0.0, 2.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(0.0, (-1687.021338460995), 2.0)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(2.0, 0.0, 0.0)
weightedObservedPointArray0[5] = weightedObservedPoint5
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser2 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser3 = ParameterGuesser(weightedObservedPointArray0)
doubleArray2 = gaussianFitter_ParameterGuesser1.guess()
doubleArray3 = gaussianFitter_ParameterGuesser0.guess()
weightedObservedPointArray1 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
weightedObservedPoint6 = WeightedObservedPoint(2.0, 0.0, 0.0)
weightedObservedPointArray1[0] = weightedObservedPoint6
doubleArray4 = gaussianFitter_ParameterGuesser2.guess()
doubleArray5 = gaussianFitter_ParameterGuesser2.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 305
# --- translated method: test305 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(4)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 1028.0758837614312, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 1.0, 0.5)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(1.0, 0.0, 1028.0758837614312)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, 2208.41763580461, 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2618
# --- translated method: test2618 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(7)
weightedObservedPoint0 = WeightedObservedPoint(1867.2837719282452, 3258.684444, 1867.2837719282452)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-520.8619525946), 1046.5966, 1046.5966)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint((-1255.3828072), 1046.5966, (-520.8619525946))
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-520.8619525946), 3258.684444, (-520.8619525946))
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(1288.119353, (-1392.86583318), (-1392.86583318))
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(1046.5966, 1046.5966, (-1401.6411))
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPoint6 = WeightedObservedPoint((-7.800414592973399E-9), (-7.800414592973399E-9), (-0.33333333333333287))
weightedObservedPointArray0[6] = weightedObservedPoint6
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
weightedObservedPoint7 = WeightedObservedPoint((-1255.3828072), 1046.5966, 1046.5966)
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 942
# --- translated method: test942 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
weightedObservedPoint0 = WeightedObservedPoint(9.220590270857665E-9, 9.220590270857665E-9, 9.220590270857665E-9)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(6.0, 1.1102230246251565E-14, (-1625.720370188))
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(6.0, (-1625.720370188), 0.1666666505023083)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.1666666505023083, 1339.431147082, 1339.431147082)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(1339.431147082, 9.220590270857665E-9, (-242.848374))
weightedObservedPointArray0[4] = weightedObservedPoint4
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
doubleArray3 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser2 = ParameterGuesser(weightedObservedPointArray0)
doubleArray4 = gaussianFitter_ParameterGuesser1.guess()
gaussianFitter_ParameterGuesser3 = ParameterGuesser(weightedObservedPointArray0)
doubleArray5 = gaussianFitter_ParameterGuesser3.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 1852
# --- translated method: test1852 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(9)
weightedObservedPoint0 = WeightedObservedPoint(6735.3448855, (-1.0), 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-1.0), 6735.3448855, 6735.3448855)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(2514.5002114368126, 0.0, 2562.984107964123)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(5.0, (-77.292909499), (-1.0))
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(2514.5002114368126, 2562.984107964123, 2074.313172957)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint((-77.292909499), 2562.984107964123, (-972.9))
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPoint6 = WeightedObservedPoint((-1.0), 5.0, (-1.0))
weightedObservedPointArray0[6] = weightedObservedPoint6
weightedObservedPoint7 = WeightedObservedPoint(2074.313172957, (-1.0), (-972.9))
weightedObservedPointArray0[7] = weightedObservedPoint7
weightedObservedPoint8 = WeightedObservedPoint(2562.984107964123, (-136.0), 2074.313172957)
weightedObservedPointArray0[8] = weightedObservedPoint8
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 853
# --- translated method: test853 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(4)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 1028.0758837614312, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 1.0, 1028.0758837614312)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(1.0, 0.0, 1028.0758837614312)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, 2208.41763580461, 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 58
# --- translated method: test58 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(3)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(Double.POSITIVE_INFINITY, 0.0, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
weightedObservedPointArray0[2] = weightedObservedPoint2
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
doubleArray3 = gaussianFitter_ParameterGuesser0.guess()
doubleArray4 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray5 = gaussianFitter_ParameterGuesser0.guess()
doubleArray6 = gaussianFitter_ParameterGuesser1.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 8
# --- translated method: test8 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
weightedObservedPoint0 = WeightedObservedPoint(1.0, 0.0, 0.5)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-3510.7), 0.0, 1086.6)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint((-2283.1236776), 1.0, 1086.6)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-3510.7), (-2905.3340556003), 1.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(1.0, 1.0, 1.0E-12)
weightedObservedPointArray0[4] = weightedObservedPoint4
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser2 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser2.guess()
doubleArray1 = gaussianFitter_ParameterGuesser2.guess()
gaussianFitter_ParameterGuesser3 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser4 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
doubleArray2 = JArrayJObject((3), JClass("JDouble"))
doubleArray2[0] = 1.0
doubleArray2[1] = 1086.6
doubleArray2[2] = 0.5
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
gaussianFitter0.fit(doubleArray2)

# Test 2656
# --- translated method: test2656 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(9)
weightedObservedPoint0 = WeightedObservedPoint((-1.0), (-1.0), 9.223372036854776E18)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(Double.POSITIVE_INFINITY, 9.223372036854776E18, Double.POSITIVE_INFINITY)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(6.283185307179586, (-1850.742477880037), 6.283185307179586)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(9.223372036854776E18, (-1.0), (-2273.09007))
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(Double.POSITIVE_INFINITY, 1018.7221751026972, (-1.0))
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint((-1.0), 0.0, Double.NEGATIVE_INFINITY)
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPointArray0[6] = weightedObservedPoint1
weightedObservedPoint6 = WeightedObservedPoint(9.223372036854776E18, (-1.0), 0.0)
weightedObservedPointArray0[7] = weightedObservedPoint6
weightedObservedPoint7 = WeightedObservedPoint(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY, 2810.04015)
weightedObservedPointArray0[8] = weightedObservedPoint7
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2531
# --- translated method: test2531 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(9)
weightedObservedPoint0 = WeightedObservedPoint((-1.0), (-1.0), 9.223372036854776E18)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(Double.POSITIVE_INFINITY, 9.223372036854776E18, Double.POSITIVE_INFINITY)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(6.283185307179586, (-1850.742477880037), 6.283185307179586)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(9.223372036854776E18, (-1.0), (-2273.09007))
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(Double.POSITIVE_INFINITY, 1018.7221751026972, (-1.0))
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint((-1.0), 0.0, Double.NEGATIVE_INFINITY)
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPoint6 = WeightedObservedPoint((-1.0), 4623.93, 9.223372036854776E18)
weightedObservedPointArray0[6] = weightedObservedPoint6
weightedObservedPoint7 = WeightedObservedPoint(9.223372036854776E18, (-1.0), 1018.7221751026972)
weightedObservedPointArray0[7] = weightedObservedPoint7
weightedObservedPoint8 = WeightedObservedPoint(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY, 2810.04015)
weightedObservedPointArray0[8] = weightedObservedPoint8
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3078
# --- translated method: test3078_dup1 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(3)
weightedObservedPoint0 = WeightedObservedPoint((-1.0), (-1.0), (-1992.73320345497))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-1.0), 0.0, (-2136.671851294781))
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint((-1.0), 0.0, (-2136.671851294781))
weightedObservedPointArray0[2] = weightedObservedPoint2
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
doubleArray3 = gaussianFitter_ParameterGuesser0.guess()
doubleArray4 = gaussianFitter_ParameterGuesser1.guess()
doubleArray5 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2115
# --- translated method: test2115 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(3)
weightedObservedPoint0 = WeightedObservedPoint((-1.0), (-1529.9812), (-1992.73320345497))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-1.0), 0.0, (-2136.671851294781))
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint((-1.0), 0.0, (-2136.671851294781))
weightedObservedPointArray0[2] = weightedObservedPoint2
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray2 = gaussianFitter_ParameterGuesser1.guess()
doubleArray3 = gaussianFitter_ParameterGuesser0.guess()
doubleArray4 = gaussianFitter_ParameterGuesser0.guess()
doubleArray5 = gaussianFitter_ParameterGuesser1.guess()
doubleArray6 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
gaussianFitter0.addObservedPoint(599.28434580177, 1899.2)
gaussianFitter0.addObservedPoint(0.0, 0.0)
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 2 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2716
# --- translated method: test2716 ---
differentiableMultivariateVectorialOptimizer0 = None
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
weightedObservedPointArray0 = gaussianFitter0.getObservations()
double0 = 0.0
gaussianFitter0.addObservedPoint(0.0, 0.0)
gaussianFitter0.addObservedPoint(0.0, 0.0, 0.0)
gaussianFitter0.addObservedPoint(0.0, 0.0)
gaussianFitter0.addObservedPoint(3586.962790654, 3586.962790654)
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
gaussianFitter0.fit()

# Test 2490
# --- translated method: test2490 ---
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
weightedObservedPointArray0 = gaussianFitter0.getObservations()
gaussianFitter0.clearObservations()
gaussianFitter0.addObservedPoint(0.0, 0.0)
gaussianFitter0.addObservedPoint((-1.0), 0.0, 0.0)
gaussianFitter0.addObservedPoint((-1.0), 0.0)
gaussianFitter0.addObservedPoint(3586.962790654, 3586.962790654)
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
gaussianFitter0.fit()

# Test 2026
# --- translated method: test2026 ---
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
weightedObservedPointArray0 = gaussianFitter0.getObservations()
gaussianFitter0.clearObservations()
gaussianFitter0.addObservedPoint(0.0, 0.0)
gaussianFitter0.addObservedPoint(0.0, 0.0, 0.0)
gaussianFitter0.addObservedPoint(0.0, 0.0)
gaussianFitter0.addObservedPoint(3586.962790654, 3586.962790654)
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
gaussianFitter0.fit()

# Test 3021
# --- translated method: test3021 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(4)
weightedObservedPoint0 = WeightedObservedPoint(1.0, 1.0, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 1.0, 1.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 1.0, 1.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-1152.712196405), (-1152.712196405), 1.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
doubleArray3 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
doubleArray4 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0.addObservedPoint(1.625, 1.0, 1.0)
gaussianFitter0.addObservedPoint(0.0, 1.0, 1.0)
gaussianFitter0.addObservedPoint(1706.63757, (-1152.712196405))
gaussianFitter0.addObservedPoint(0.0, 0.0)
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
gaussianFitter0.fit()

# Test 22
# --- translated method: test22 ---
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
weightedObservedPointArray0 = gaussianFitter0.getObservations()
gaussianFitter0.addObservedPoint(0.0, 0.0)
gaussianFitter0.addObservedPoint(0.0, 0.0, 0.0)
gaussianFitter0.addObservedPoint(0.0, 0.0)
gaussianFitter0.addObservedPoint(3586.962790654, 3586.962790654)
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
gaussianFitter0.fit()

# Test 4044
# --- translated method: test4044 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(9)
weightedObservedPoint0 = WeightedObservedPoint(1353.3086253715956, (-3501.2840841632), (-1.0))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(1353.3086253715956, 2394.44, 149.00867502163783)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint((-3501.2840841632), 0.0, 1327.3729)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-1.0), 149.00867502163783, 1353.3086253715956)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(0.0, 1894.2976768778753, (-3501.2840841632))
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPoint6 = WeightedObservedPoint(1894.2976768778753, (-2047.6683058346719), 1894.2976768778753)
weightedObservedPointArray0[6] = weightedObservedPoint6
weightedObservedPoint7 = WeightedObservedPoint(0.0, 0.0, 0.5)
weightedObservedPointArray0[7] = weightedObservedPoint7
weightedObservedPoint8 = WeightedObservedPoint(6.283185307179586, 0.0, (-3501.2840841632))
weightedObservedPointArray0[8] = weightedObservedPoint8
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 4023
# --- translated method: test4023 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(4)
weightedObservedPoint0 = WeightedObservedPoint((-1778.27450607171), (-1588.321102839703), (-1778.27450607171))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(985.1518240702893, 0.0, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint((-1588.321102839703), (-1778.27450607171), 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-1778.27450607171), 43.624483228037235, (-1778.27450607171))
weightedObservedPointArray0[3] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
weightedObservedPointArray1 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(6)
weightedObservedPointArray1[0] = weightedObservedPoint2
weightedObservedPointArray1[1] = weightedObservedPoint2
weightedObservedPointArray1[2] = weightedObservedPoint1
weightedObservedPointArray1[3] = weightedObservedPoint0
weightedObservedPointArray1[4] = weightedObservedPoint3
weightedObservedPointArray1[5] = weightedObservedPoint2
gaussianFitter_ParameterGuesser2 = ParameterGuesser(weightedObservedPointArray1)
doubleArray1 = gaussianFitter_ParameterGuesser2.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3446
# --- translated method: test3446 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(6)
weightedObservedPoint0 = WeightedObservedPoint(378.8439, 378.8439, 378.8439)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 0.0, 378.8439)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 378.8439, Double.NEGATIVE_INFINITY)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, 378.8439, 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(296.250343969, 378.8439, (-779.0))
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint((-1104.3), (-779.0), (-779.0))
weightedObservedPointArray0[5] = weightedObservedPoint5
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
weightedObservedPoint6 = WeightedObservedPoint(378.8439, 1508.7, 0.0)
weightedObservedPoint7 = WeightedObservedPoint((-779.0), Double.NEGATIVE_INFINITY, (-266.1292))
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser1.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
gaussianFitter0.addObservedPoint(0.0, Double.NEGATIVE_INFINITY)
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 1 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3635
# --- translated method: test3635 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(9)
weightedObservedPoint0 = WeightedObservedPoint(1353.3086253715956, (-3501.2840841632), (-1.0))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(1353.3086253715956, 2394.44, 149.00867502163783)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint((-3501.2840841632), 0.0, 1327.3729)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-1.0), 149.00867502163783, 1353.3086253715956)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(0.0, 1894.2976768778753, (-3501.2840841632))
weightedObservedPointArray0[5] = weightedObservedPoint1
weightedObservedPoint6 = WeightedObservedPoint(1894.2976768778753, (-2047.6683058346719), 1894.2976768778753)
weightedObservedPointArray0[6] = weightedObservedPoint6
weightedObservedPointArray0[7] = weightedObservedPoint3
weightedObservedPoint7 = WeightedObservedPoint(6.283185307179586, 0.0, (-3501.2840841632))
weightedObservedPointArray0[8] = weightedObservedPoint7
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3563
# --- translated method: test3563 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(8)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 1289.95405649763, 2.2250738585072014E-306)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 1289.95405649763, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(1289.95405649763, 2.2250738585072014E-306, 1.1102230246251565E-14)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(1.1102230246251565E-14, 1289.95405649763, 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(Double.NEGATIVE_INFINITY, Double.NEGATIVE_INFINITY, 1.1102230246251565E-14)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(2366.23290205976, Double.NEGATIVE_INFINITY, (-1376.5223542842))
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPoint6 = WeightedObservedPoint(2.2250738585072014E-306, 1289.95405649763, 1508.7)
weightedObservedPointArray0[6] = weightedObservedPoint6
weightedObservedPoint7 = WeightedObservedPoint(2.2250738585072014E-306, Double.NEGATIVE_INFINITY, 1.1102230246251565E-14)
weightedObservedPointArray0[7] = weightedObservedPoint7
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3430
# --- translated method: test3430 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(6)
weightedObservedPoint0 = WeightedObservedPoint(378.8439, 378.8439, 378.8439)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPointArray0[1] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 378.8439, Double.NEGATIVE_INFINITY)
weightedObservedPointArray0[2] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 378.8439, 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(296.250343969, 378.8439, (-779.0))
weightedObservedPointArray0[4] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint((-1104.3), (-779.0), (-779.0))
weightedObservedPointArray0[5] = weightedObservedPoint4
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
weightedObservedPoint5 = WeightedObservedPoint(378.8439, 1508.7, 0.0)
weightedObservedPoint6 = WeightedObservedPoint((-779.0), Double.NEGATIVE_INFINITY, (-266.1292))
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser1.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
gaussianFitter0.addObservedPoint(0.0, Double.NEGATIVE_INFINITY)
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 1 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2379
# --- translated method: test2379 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(4)
weightedObservedPoint0 = WeightedObservedPoint((-1.0), (-1.0), 2551.408766)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-1.0), 2551.408766, 2.147483647E9)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(2551.408766, 0.0, (-376.9146598))
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, (-1.0), 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 132
# --- translated method: test132 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(8)
weightedObservedPoint0 = WeightedObservedPoint(0.0, 1289.95405649763, 2.2250738585072014E-306)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 1289.95405649763, (-146.0251873192559))
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(1289.95405649763, 1605.663, 1.1102230246251565E-14)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(1.1102230246251565E-14, 1289.95405649763, 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(Double.NEGATIVE_INFINITY, Double.NEGATIVE_INFINITY, 1.1102230246251565E-14)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(2366.23290205976, Double.NEGATIVE_INFINITY, (-1376.5223542842))
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPoint6 = WeightedObservedPoint(2.2250738585072014E-306, (-146.0251873192559), 1508.7)
weightedObservedPointArray0[6] = weightedObservedPoint6
weightedObservedPoint7 = WeightedObservedPoint(2.2250738585072014E-306, Double.NEGATIVE_INFINITY, 1.1102230246251565E-14)
weightedObservedPointArray0[7] = weightedObservedPoint7
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3691
# --- translated method: test3691 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(7)
weightedObservedPoint0 = WeightedObservedPoint(0.0, (-808.0), (-808.0))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 0.0, Double.POSITIVE_INFINITY)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY, (-965.0))
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, Double.POSITIVE_INFINITY, 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint((-883.865), 0.0, 2383.020194704086)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(345.462061, 2859.4, (-262.87653))
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPoint6 = WeightedObservedPoint(Double.POSITIVE_INFINITY, (-913.36533794876), (-984.5782707917643))
weightedObservedPointArray0[6] = weightedObservedPoint6
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3386
# --- translated method: test3386 ---
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
weightedObservedPoint0 = WeightedObservedPoint(2486.562967329781, 0.7249995199969751, 1.0E-12)
weightedObservedPoint1 = WeightedObservedPoint(0.7249995199969751, 0.7249995199969751, 548.0)
weightedObservedPoint2 = WeightedObservedPoint((-321.793655181), (-321.793655181), 2486.562967329781)
weightedObservedPoint3 = WeightedObservedPoint(402.341976742544, 2123.09139, 0.0)
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
weightedObservedPointArray0[0] = weightedObservedPoint1
weightedObservedPointArray0[1] = weightedObservedPoint0
weightedObservedPoint4 = WeightedObservedPoint(1380.5882076, 2.0, 2486.562967329781)
weightedObservedPointArray0[2] = weightedObservedPoint4
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPointArray0[4] = weightedObservedPoint1
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
differentiableMultivariateVectorialOptimizer0 = None
gaussianFitter1 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
gaussianFitter2 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter2.fit()

# Test 3444
# --- translated method: test3444 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
weightedObservedPoint0 = WeightedObservedPoint(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, Double.NEGATIVE_INFINITY, Double.POSITIVE_INFINITY)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(Double.NEGATIVE_INFINITY, Double.NEGATIVE_INFINITY, Double.POSITIVE_INFINITY)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(Double.POSITIVE_INFINITY, 0.0, Double.POSITIVE_INFINITY)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(0.0, (-11.422249931715347), 0.0)
weightedObservedPointArray0[4] = weightedObservedPoint4
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3647
# --- translated method: test3647 ---
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(4)
weightedObservedPoint0 = WeightedObservedPoint(0.0, (-1083.166114), 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(1.07374221298007E9, 0.0, 0.0)
weightedObservedPointArray1 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(7)
weightedObservedPointArray1[0] = weightedObservedPoint0
weightedObservedPointArray1[1] = weightedObservedPoint0
weightedObservedPointArray1[2] = weightedObservedPoint0
weightedObservedPointArray1[3] = weightedObservedPoint1
weightedObservedPointArray1[4] = weightedObservedPoint1
weightedObservedPointArray1[5] = weightedObservedPoint0
weightedObservedPointArray1[6] = weightedObservedPoint0
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray1)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray1)
doubleArray3 = gaussianFitter_ParameterGuesser1.guess()
gaussianFitter_ParameterGuesser2 = ParameterGuesser(weightedObservedPointArray0)
doubleArray4 = gaussianFitter_ParameterGuesser0.guess()
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3643
# --- translated method: test3643 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(7)
weightedObservedPoint0 = WeightedObservedPoint(Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY, Double.POSITIVE_INFINITY)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-1003.6672), Double.POSITIVE_INFINITY, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(Double.POSITIVE_INFINITY, 0.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(Double.POSITIVE_INFINITY, 0.0, 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(0.0, 3343.6819812, 0.0)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(0.0, (-1003.6672), 0.0)
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPoint6 = WeightedObservedPoint(0.0, 4.53298771, (-1.0))
weightedObservedPointArray0[6] = weightedObservedPoint6
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3343
# --- translated method: test3343 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(7)
weightedObservedPoint0 = WeightedObservedPoint((-1095.5128), 4293.661000202, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, (-1113.0), 2405.490220864609)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(0.0, 4293.661000202, (-1095.5128))
weightedObservedPointArray0[2] = weightedObservedPoint1
weightedObservedPoint3 = WeightedObservedPoint(2405.490220864609, (-1095.5128), 603.05901355226)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint((-815.43), 603.05901355226, (-1095.5128))
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint((-1095.5128), (-815.43), 0.0)
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPoint6 = WeightedObservedPoint(603.05901355226, 838.994, 603.05901355226)
weightedObservedPointArray0[6] = weightedObservedPoint6
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
int0 = 3148
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2386
# --- translated method: test2386 ---
differentiableMultivariateVectorialOptimizer0 = None
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(4)
weightedObservedPoint0 = WeightedObservedPoint(0.0, (-1083.166114), 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(1.07374221298007E9, 0.0, 2568.5272933)
weightedObservedPointArray1 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(7)
weightedObservedPointArray1[0] = weightedObservedPoint0
weightedObservedPointArray1[1] = weightedObservedPoint0
weightedObservedPointArray1[2] = weightedObservedPoint0
weightedObservedPointArray1[3] = weightedObservedPoint1
weightedObservedPointArray1[4] = weightedObservedPoint1
weightedObservedPointArray1[5] = weightedObservedPoint0
weightedObservedPointArray1[6] = weightedObservedPoint0
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray1)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
doubleArray3 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray1)
doubleArray4 = gaussianFitter_ParameterGuesser1.guess()
gaussianFitter_ParameterGuesser2 = ParameterGuesser(weightedObservedPointArray0)
differentiableMultivariateVectorialOptimizer1 = None
int0 = 0
doubleArray5 = gaussianFitter_ParameterGuesser0.guess()
int1 = (-1969)
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2128
# --- translated method: test2128 ---
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(4)
weightedObservedPoint0 = WeightedObservedPoint(1340.045862, (-1526.526287), (-1526.526287))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-1526.526287), (-650.06241791), (-650.06241791))
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(1340.045862, 1647.084, 3308.26586)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(1101.232, 1585.0582799175, 1340.045862)
weightedObservedPointArray0[3] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 186
# --- translated method: test186 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
weightedObservedPoint0 = WeightedObservedPoint((-1.0), 0.0, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint((-714.6889), 0.0, 2270.2762)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(2270.2762, 0.0, 2270.2762)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint((-2080.0020772969), 0.0, 0.0)
weightedObservedPointArray0[4] = weightedObservedPoint4
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
doubleArray3 = gaussianFitter_ParameterGuesser0.guess()
doubleArray4 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray5 = gaussianFitter_ParameterGuesser1.guess()
gaussianFitter_ParameterGuesser2 = ParameterGuesser(weightedObservedPointArray0)
int0 = 0
int1 = 3148
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3541
# --- translated method: test3541 ---
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
gaussianFitter0.addObservedPoint(0.0, 0.0, 746.309858681464)
weightedObservedPoint0 = WeightedObservedPoint(603.05901355226, 603.05901355226, 1584.5671936)
gaussianFitter0.addObservedPoint(weightedObservedPoint0)
gaussianFitter0.addObservedPoint(Double.NaN, 0.0)
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
gaussianFitter0.fit()

# Test 4282
# --- translated method: test4282 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(9)
weightedObservedPoint0 = WeightedObservedPoint(1.0, 1.0, 1.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(1.0, 0.0, 1.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(1.0, 0.0, 1.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, 0.0, (-2058.121338479964))
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(2217.265724884, 1.0, 2217.265724884)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(0.0, 2855.7, 1.0)
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPoint6 = WeightedObservedPoint(0.0, (-277.14248875704), 2855.7)
weightedObservedPointArray0[6] = weightedObservedPoint6
weightedObservedPoint7 = WeightedObservedPoint((-1.0), (-1.0), (-277.14248875704))
weightedObservedPointArray0[7] = weightedObservedPoint7
weightedObservedPoint8 = WeightedObservedPoint(1.0, (-277.14248875704), 2855.7)
weightedObservedPointArray0[8] = weightedObservedPoint8
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 4028
# --- translated method: test4028 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(9)
weightedObservedPoint0 = WeightedObservedPoint(2.2250738585072014E-306, 2.2250738585072014E-306, Double.POSITIVE_INFINITY)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(2.0, (-3781.2907), 2.2250738585072014E-306)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(1044.4456279411781, 0.0, 2.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-3781.2907), (-1.0), 2.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(2.2250738585072014E-306, 0.0, 857.357099302137)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(0.0, (-3781.2907), (-3781.2907))
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPoint6 = WeightedObservedPoint(0.0, 0.0, 2.0)
weightedObservedPointArray0[6] = weightedObservedPoint6
weightedObservedPoint7 = WeightedObservedPoint(2.2250738585072014E-306, 2.0, 2.0)
weightedObservedPointArray0[7] = weightedObservedPoint7
weightedObservedPoint8 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[8] = weightedObservedPoint8
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2465
# --- translated method: test2465 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(9)
weightedObservedPoint0 = WeightedObservedPoint(2.2250738585072014E-306, 2.2250738585072014E-306, Double.POSITIVE_INFINITY)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(2.0, (-3781.2907), 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(1044.4456279411781, 0.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-3781.2907), (-1.0), 2.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(2.2250738585072014E-306, 0.0, 857.357099302137)
weightedObservedPointArray0[4] = weightedObservedPoint3
weightedObservedPoint5 = WeightedObservedPoint(0.0, (-3781.2907), 0.0)
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPoint6 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[6] = weightedObservedPoint6
weightedObservedPoint7 = WeightedObservedPoint(2.2250738585072014E-306, 2.0, 2.0)
weightedObservedPointArray0[7] = weightedObservedPoint7
weightedObservedPoint8 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[8] = weightedObservedPoint8
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3172
# --- translated method: test3172 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(6)
weightedObservedPoint0 = WeightedObservedPoint(347.06031, 347.06031, (-1.0))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(1612.9254776550642, 1612.9254776550642, 347.06031)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint((-1475.82790888581), 1612.9254776550642, 148.9677828927626)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(347.06031, 9.223372036854776E18, 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint((-1475.82790888581), (-1.0), 1612.9254776550642)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(0.0, 0.0, 9.223372036854776E18)
weightedObservedPointArray0[5] = weightedObservedPoint5
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3945
# --- translated method: test3945 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(4)
weightedObservedPoint0 = WeightedObservedPoint((-2055.0), -0.0, (-2055.0))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(1836.808894826971, -0.0, (-1396.685207))
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint((-812.5), (-3109.08037601), (-1396.685207))
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(1836.808894826971, (-3137.8609196279), 1836.808894826971)
weightedObservedPointArray0[3] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
well19937c0 = Well19937c()
gaussianRandomGenerator0 = GaussianRandomGenerator(well19937c0)
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 4152
# --- translated method: test4152 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(4)
weightedObservedPoint0 = WeightedObservedPoint((-2055.0), -0.0, (-2055.0))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(1836.808894826971, -0.0, (-1391.5062556702758))
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint((-812.5), (-3109.08037601), (-1391.5062556702758))
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(1836.808894826971, (-3137.8609196279), 1836.808894826971)
weightedObservedPointArray0[3] = weightedObservedPoint1
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
well19937c0 = Well19937c()
gaussianRandomGenerator0 = GaussianRandomGenerator(well19937c0)
doubleArray2 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 681
# --- translated method: test681 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(9)
weightedObservedPoint0 = WeightedObservedPoint(2.2250738585072014E-306, 2.2250738585072014E-306, Double.POSITIVE_INFINITY)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(2.0, (-3781.2907), 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(1044.4456279411781, 0.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-3781.2907), (-1.0), 2.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(2.2250738585072014E-306, 0.0, 857.357099302137)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(0.0, (-3781.2907), 0.0)
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPoint6 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[6] = weightedObservedPoint6
weightedObservedPoint7 = WeightedObservedPoint(2.2250738585072014E-306, 2.0, 2.0)
weightedObservedPointArray0[7] = weightedObservedPoint7
weightedObservedPoint8 = WeightedObservedPoint(0.0, 0.0, 0.0)
weightedObservedPointArray0[8] = weightedObservedPoint8
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 3665
# --- translated method: test3665 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(6)
weightedObservedPoint0 = WeightedObservedPoint(1.1102230246251565E-14, 1.1102230246251565E-14, 1.1102230246251565E-14)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(1.1102230246251565E-14, (-1.0), 1.1102230246251565E-14)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(768.0, 768.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(768.0, 768.0, (-1.0))
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint((-148.743), (-1230.8), (-929.0))
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(1767.0, (-148.743), 1767.0)
weightedObservedPointArray0[5] = weightedObservedPoint5
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2394
# --- translated method: test2394 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(9)
weightedObservedPoint0 = WeightedObservedPoint(1.1102230246251565E-14, 1.1102230246251565E-14, 0.0)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-1937.4558483), 0.0, 970.3200200269)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(1.1102230246251565E-14, 1.1102230246251565E-14, Double.POSITIVE_INFINITY)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(970.3200200269, 970.3200200269, (-2253.0274379))
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint((-2253.0274379), 907.712, 0.0)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(1.1102230246251565E-14, 1.0, 0.5)
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPoint6 = WeightedObservedPoint(1.0E-12, 1.1102230246251565E-14, 0.5)
weightedObservedPointArray0[6] = weightedObservedPoint6
weightedObservedPoint7 = WeightedObservedPoint(1.0, (-1937.4558483), 1.0)
weightedObservedPointArray0[7] = weightedObservedPoint7
weightedObservedPoint8 = WeightedObservedPoint(0.0, 0.0, (-1906.284765326))
weightedObservedPointArray0[8] = weightedObservedPoint8
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 854
# --- translated method: test854 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(4)
weightedObservedPoint0 = WeightedObservedPoint(2929.8889505254847, 2929.8889505254847, 2929.8889505254847)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-2432.656662), (-1.1529355770535819), (-2432.656662))
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint((-3046.301378388551), 0.0, (-2432.656662))
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(300.0, 300.0, 1385.22283584)
weightedObservedPointArray0[3] = weightedObservedPoint3
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 694
# --- translated method: test694 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(9)
weightedObservedPoint0 = WeightedObservedPoint(0.0, Double.POSITIVE_INFINITY, 6.283185307179586)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint(3466.9024, Double.POSITIVE_INFINITY, 0.0)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(6.283185307179586, 0.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, 615.0218908669972, 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(0.0, (-2064.4435834571295), (-2437.0))
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(1.0E-12, (-1.0), 0.0)
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPoint6 = WeightedObservedPoint((-1.0), 0.0, 0.0)
weightedObservedPointArray0[6] = weightedObservedPoint6
weightedObservedPoint7 = WeightedObservedPoint(Double.NEGATIVE_INFINITY, Double.NEGATIVE_INFINITY, (-3991.36078594096))
weightedObservedPointArray0[7] = weightedObservedPoint7
weightedObservedPoint8 = WeightedObservedPoint(615.0218908669972, 1257.3092185, 0.0)
weightedObservedPointArray0[8] = weightedObservedPoint8
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
gaussianFitter0.fit(doubleArray0)

# Test 2509
# --- translated method: test2509 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
weightedObservedPoint0 = WeightedObservedPoint(0.0, (-1895.769587), (-1895.769587))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-2839.2651), (-1895.769587), (-1895.769587))
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint((-1.0), 0.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, (-2046.9371392803992), 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint((-2839.2651), 0.0, (-1.0))
weightedObservedPointArray0[4] = weightedObservedPoint4
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray2 = gaussianFitter_ParameterGuesser1.guess()
gaussianRandomGenerator0 = GaussianRandomGenerator(JObject(None, JClass("org.apache.commons.math.random.RandomGenerator")))
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2464
# --- translated method: test2464 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(5)
weightedObservedPoint0 = WeightedObservedPoint(0.0, (-1895.769587), (-1895.769587))
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-1895.769587), (-1895.769587), (-1895.769587))
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint((-1.0), 0.0, 0.0)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint(0.0, (-2046.9371392803992), 0.0)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint(0.0, 0.0, (-1.0))
weightedObservedPointArray0[4] = weightedObservedPoint4
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
doubleArray1 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter_ParameterGuesser1 = ParameterGuesser(weightedObservedPointArray0)
doubleArray2 = gaussianFitter_ParameterGuesser1.guess()
gaussianRandomGenerator0 = GaussianRandomGenerator(JObject(None, JClass("org.apache.commons.math.random.RandomGenerator")))
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()

# Test 2480
# --- translated method: test2480 ---
weightedObservedPointArray0 = JArray(JClass("org.apache.commons.math.optimization.fitting.WeightedObservedPoint"))(7)
weightedObservedPoint0 = WeightedObservedPoint(915.172, 915.172, 1887.5362)
weightedObservedPointArray0[0] = weightedObservedPoint0
weightedObservedPoint1 = WeightedObservedPoint((-4801.31), (-4801.31), 791.70184874023)
weightedObservedPointArray0[1] = weightedObservedPoint1
weightedObservedPoint2 = WeightedObservedPoint(915.172, 915.172, 791.70184874023)
weightedObservedPointArray0[2] = weightedObservedPoint2
weightedObservedPoint3 = WeightedObservedPoint((-4801.31), 1887.5362, 1887.5362)
weightedObservedPointArray0[3] = weightedObservedPoint3
weightedObservedPoint4 = WeightedObservedPoint((-4801.31), 915.172, 915.172)
weightedObservedPointArray0[4] = weightedObservedPoint4
weightedObservedPoint5 = WeightedObservedPoint(915.172, (-360.2702970545), (-1382.0))
weightedObservedPointArray0[5] = weightedObservedPoint5
weightedObservedPoint6 = WeightedObservedPoint((-1382.0), 0.0, (-1382.0))
weightedObservedPointArray0[6] = weightedObservedPoint6
gaussianFitter_ParameterGuesser0 = ParameterGuesser(weightedObservedPointArray0)
doubleArray0 = gaussianFitter_ParameterGuesser0.guess()
gaussianFitter0 = GaussianFitter(JObject(None, JClass("org.apache.commons.math.optimization.DifferentiableMultivariateVectorialOptimizer")))
# Undeclared exception: org.apache.commons.math.exception.NumberIsTooSmallException
# 0 is smaller than the minimum (3)
gaussianFitter0.fit()
