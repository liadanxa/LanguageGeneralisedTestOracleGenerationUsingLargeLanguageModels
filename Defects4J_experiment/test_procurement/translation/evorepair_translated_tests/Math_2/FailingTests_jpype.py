# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_2\FailingTests.java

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
from java.util.stream import DoubleStream
from java.util.stream import IntStream
from java.util.stream import LongStream
from org.apache.commons.math3.distribution import HypergeometricDistribution
from org.apache.commons.math3.random import ISAACRandom
from org.apache.commons.math3.random import JDKRandomGenerator
from org.apache.commons.math3.random import MersenneTwister
from org.apache.commons.math3.random import RandomAdaptor
from org.apache.commons.math3.random import RandomGenerator
from org.apache.commons.math3.random import SynchronizedRandomGenerator
from org.apache.commons.math3.random import Well1024a
from org.apache.commons.math3.random import Well19937a
from org.apache.commons.math3.random import Well19937c
from org.apache.commons.math3.random import Well44497a
from org.apache.commons.math3.random import Well44497b
from org.apache.commons.math3.random import Well512a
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

# Test 822
# --- translated method: test822 ---
hypergeometricDistribution0 = HypergeometricDistribution(5020, 2, 2)
double0 = hypergeometricDistribution0.upperCumulativeProbability(2)
double1 = hypergeometricDistribution0.upperCumulativeProbability(204)
double2 = hypergeometricDistribution0.getNumericalVariance()
int0 = hypergeometricDistribution0.getSupportLowerBound()
int1 = hypergeometricDistribution0.sample()
double3 = hypergeometricDistribution0.cumulativeProbability(2)
int2 = hypergeometricDistribution0.getNumberOfSuccesses()
double4 = hypergeometricDistribution0.getNumericalVariance()
double5 = hypergeometricDistribution0.cumulativeProbability(0)
hypergeometricDistribution0.reseedRandomGenerator((JLong(-2836)))
double6 = hypergeometricDistribution0.cumulativeProbability(0)
boolean0 = hypergeometricDistribution0.isSupportConnected()
hypergeometricDistribution0.reseedRandomGenerator(JLong(1))
double7 = hypergeometricDistribution0.getNumericalMean()
double8 = hypergeometricDistribution0.getNumericalVariance()
hypergeometricDistribution0.reseedRandomGenerator(204)
int3 = hypergeometricDistribution0.getPopulationSize()
double9 = hypergeometricDistribution0.getNumericalMean()
double10 = hypergeometricDistribution0.getNumericalVariance()
double11 = hypergeometricDistribution0.getNumericalVariance()
double12 = hypergeometricDistribution0.probability(0)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (-1,808) must be less than or equal to upper endpoint (-3,946)
hypergeometricDistribution0.cumulativeProbability((-1808), (-3946))
} catch(Throwable t) {
verifyOracleException(t)

# Test 32
# --- translated method: test32 ---
hypergeometricDistribution0 = HypergeometricDistribution(5020, 0, 0)
double0 = hypergeometricDistribution0.upperCumulativeProbability(204)
double1 = hypergeometricDistribution0.getNumericalVariance()
int0 = hypergeometricDistribution0.getSupportLowerBound()
int1 = hypergeometricDistribution0.sample()
double2 = hypergeometricDistribution0.cumulativeProbability(0)
int2 = hypergeometricDistribution0.getNumberOfSuccesses()
double3 = hypergeometricDistribution0.getNumericalVariance()
double4 = hypergeometricDistribution0.cumulativeProbability(0)
hypergeometricDistribution0.reseedRandomGenerator((JLong(-2836)))
double5 = hypergeometricDistribution0.cumulativeProbability(0)
boolean0 = hypergeometricDistribution0.isSupportConnected()
hypergeometricDistribution0.reseedRandomGenerator(JLong(1))
double6 = hypergeometricDistribution0.getNumericalMean()
double7 = hypergeometricDistribution0.getNumericalVariance()
hypergeometricDistribution0.reseedRandomGenerator(204)
int3 = hypergeometricDistribution0.getPopulationSize()
double8 = hypergeometricDistribution0.getNumericalMean()
double9 = hypergeometricDistribution0.getNumericalVariance()
double10 = hypergeometricDistribution0.getNumericalVariance()
double11 = hypergeometricDistribution0.probability(0)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (-1,808) must be less than or equal to upper endpoint (-3,946)
hypergeometricDistribution0.cumulativeProbability((-1808), (-3946))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2942
# --- translated method: test2942 ---
int0 = 126
Random.setNextRandom(126)
hypergeometricDistribution0 = HypergeometricDistribution(126, 124, 1)
int1 = hypergeometricDistribution0.sample()
intArray0 = hypergeometricDistribution0.sample(124)
double0 = hypergeometricDistribution0.upperCumulativeProbability(124)
int2 = 2
double1 = hypergeometricDistribution0.probability(2)
int3 = hypergeometricDistribution0.getSupportUpperBound()
int4 = hypergeometricDistribution0.sample()
double2 = hypergeometricDistribution0.probability(935)
hypergeometricDistribution0.reseedRandomGenerator(JLong(0))
intArray1 = hypergeometricDistribution0.sample(1)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1) must be less than or equal to upper endpoint (-2,788)
hypergeometricDistribution0.cumulativeProbability(1, (-2788))
} catch(Throwable t) {
verifyOracleException(t)

# Test 919
# --- translated method: test919 ---
well512a0 = Well512a(1543)
int0 = 2
double0 = well512a0.nextGaussian()
hypergeometricDistribution0 = HypergeometricDistribution(well512a0, 1543, 2, 2)
double1 = hypergeometricDistribution0.probability(1543)
well512a0.setSeed(JLong(2))
double2 = well512a0.nextGaussian()
int1 = hypergeometricDistribution0.getSupportUpperBound()
double3 = hypergeometricDistribution0.getNumericalVariance()
double4 = hypergeometricDistribution0.upperCumulativeProbability(0)
double5 = hypergeometricDistribution0.probability(1543)
int2 = hypergeometricDistribution0.getSupportUpperBound()
hypergeometricDistribution0.reseedRandomGenerator((-2408))
int3 = hypergeometricDistribution0.getNumberOfSuccesses()
int4 = hypergeometricDistribution0.getSampleSize()
intArray0 = hypergeometricDistribution0.sample(2)
intArray1 = hypergeometricDistribution0.sample(631)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (2) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(2, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 14
# --- translated method: test14 ---
hypergeometricDistribution0 = HypergeometricDistribution(999, 0, 0)
int0 = hypergeometricDistribution0.sample()
int1 = hypergeometricDistribution0.sample()
double0 = hypergeometricDistribution0.getNumericalVariance()
hypergeometricDistribution0.reseedRandomGenerator((JLong(-1425)))
int2 = hypergeometricDistribution0.getSupportLowerBound()
int3 = hypergeometricDistribution0.getSupportUpperBound()
int4 = hypergeometricDistribution0.getSupportUpperBound()
int5 = hypergeometricDistribution0.getNumberOfSuccesses()
boolean0 = hypergeometricDistribution0.isSupportConnected()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (999) must be less than or equal to upper endpoint (1)
hypergeometricDistribution0.cumulativeProbability(999, 1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2043
# --- translated method: test2043 ---
hypergeometricDistribution0 = HypergeometricDistribution(369, 369, 369)
int0 = hypergeometricDistribution0.inverseCumulativeProbability(0.7992938814502354)
hypergeometricDistribution0.reseedRandomGenerator(369)
int1 = hypergeometricDistribution0.sample()
intArray0 = JArrayJObject((6), JClass("JInt"))
intArray0[0] = 369
intArray0[1] = 369
intArray0[3] = 49
intArray0[3] = 369
intArray0[4] = 369
intArray0[5] = 369
well1024a0 = Well1024a(intArray0)
hypergeometricDistribution1 = HypergeometricDistribution(well1024a0, 2015, 369, 2015)
int2 = hypergeometricDistribution1.sample()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (2,128) must be less than or equal to upper endpoint (369)
hypergeometricDistribution1.cumulativeProbability(2128, 369)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1272
# --- translated method: test1272 ---
hypergeometricDistribution0 = HypergeometricDistribution(369, 369, 369)
int0 = hypergeometricDistribution0.inverseCumulativeProbability(0.7992938814502354)
hypergeometricDistribution0.reseedRandomGenerator(369)
int1 = hypergeometricDistribution0.sample()
intArray0 = JArrayJObject((6), JClass("JInt"))
intArray0[0] = 369
intArray0[1] = 369
intArray0[3] = 49
intArray0[3] = 369
intArray0[4] = 369
intArray0[5] = 369
well1024a0 = Well1024a(369)
hypergeometricDistribution1 = HypergeometricDistribution(well1024a0, 1997, 369, 1997)
int2 = hypergeometricDistribution1.sample()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (2,128) must be less than or equal to upper endpoint (369)
hypergeometricDistribution1.cumulativeProbability(2128, 369)
} catch(Throwable t) {
verifyOracleException(t)

# Test 6
# --- translated method: test6 ---
hypergeometricDistribution0 = HypergeometricDistribution(895, 895, 0)
int0 = hypergeometricDistribution0.sample()
double0 = hypergeometricDistribution0.getNumericalVariance()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (0) must be less than or equal to upper endpoint (-93)
hypergeometricDistribution0.cumulativeProbability(0, (-93))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2512
# --- translated method: test2512 ---
int0 = 355
int1 = 1
hypergeometricDistribution0 = HypergeometricDistribution(355, 1, 1)
double0 = hypergeometricDistribution0.getNumericalVariance()
intArray0 = hypergeometricDistribution0.sample(1224)
int2 = hypergeometricDistribution0.getSupportLowerBound()
double1 = hypergeometricDistribution0.cumulativeProbability(355)
double2 = hypergeometricDistribution0.probability(0)
double3 = (-1750.57998)
int3 = 34
int4 = 44497
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (44,497) must be less than or equal to upper endpoint (1,224)
hypergeometricDistribution0.cumulativeProbability(44497, 1224)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1650
# --- translated method: test1650 ---
hypergeometricDistribution0 = HypergeometricDistribution(1395, 1395, 1395)
double0 = hypergeometricDistribution0.probability(725)
int0 = hypergeometricDistribution0.inverseCumulativeProbability(0.0)
hypergeometricDistribution0.reseedRandomGenerator(725)
int1 = hypergeometricDistribution0.getNumberOfSuccesses()
int2 = hypergeometricDistribution0.getPopulationSize()
double1 = hypergeometricDistribution0.upperCumulativeProbability((-1870))
hypergeometricDistribution0.reseedRandomGenerator((JLong(-1985)))
int3 = hypergeometricDistribution0.getSupportLowerBound()
double2 = hypergeometricDistribution0.upperCumulativeProbability((-1779))
double3 = hypergeometricDistribution0.cumulativeProbability(725)
int4 = hypergeometricDistribution0.sample()
double4 = hypergeometricDistribution0.getNumericalVariance()
hypergeometricDistribution0.reseedRandomGenerator(JLong(0))
int5 = hypergeometricDistribution0.getPopulationSize()
int6 = hypergeometricDistribution0.sample()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (655) must be less than or equal to upper endpoint (-4,650)
hypergeometricDistribution0.cumulativeProbability(655, (-4650))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1940
# --- translated method: test1940 ---
int0 = 2
hypergeometricDistribution0 = HypergeometricDistribution(2, 2, 2)
double0 = hypergeometricDistribution0.cumulativeProbability(2)
double1 = hypergeometricDistribution0.cumulativeProbability(2)
int1 = hypergeometricDistribution0.getSupportLowerBound()
int2 = hypergeometricDistribution0.sample()
double2 = hypergeometricDistribution0.cumulativeProbability(2)
int3 = hypergeometricDistribution0.sample()
int4 = hypergeometricDistribution0.getSampleSize()
well44497a0 = Well44497a(2)
hypergeometricDistribution1 = HypergeometricDistribution(well44497a0, 1499, 2, 466)
intArray0 = hypergeometricDistribution1.sample(2)
hypergeometricDistribution2 = HypergeometricDistribution(well44497a0, 2, 2, 2)
double3 = hypergeometricDistribution2.upperCumulativeProbability(2)
int5 = hypergeometricDistribution1.getSupportUpperBound()
int6 = hypergeometricDistribution2.sample()
double4 = hypergeometricDistribution0.calculateNumericalVariance()
int7 = hypergeometricDistribution1.getPopulationSize()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (2) must be less than or equal to upper endpoint (-325)
hypergeometricDistribution0.cumulativeProbability(2, (-325))
} catch(Throwable t) {
verifyOracleException(t)

# Test 5690
# --- translated method: test5690 ---
int0 = 0
hypergeometricDistribution0 = HypergeometricDistribution(1780, 0, 154)
intArray0 = hypergeometricDistribution0.sample(1780)
double0 = hypergeometricDistribution0.getNumericalVariance()
double1 = hypergeometricDistribution0.cumulativeProbability(0)
double2 = hypergeometricDistribution0.probability((-647))
int1 = 969
double3 = hypergeometricDistribution0.upperCumulativeProbability(1111)
well1024a0 = Well1024a(intArray0)
hypergeometricDistribution1 = HypergeometricDistribution(well1024a0, 2177, 2177, 1780)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (969) must be less than or equal to upper endpoint (154)
hypergeometricDistribution0.cumulativeProbability(969, 154)
} catch(Throwable t) {
verifyOracleException(t)

# Test 5153
# --- translated method: test5153 ---
hypergeometricDistribution0 = HypergeometricDistribution(1780, 0, 154)
intArray0 = hypergeometricDistribution0.sample(1780)
double0 = hypergeometricDistribution0.getNumericalVariance()
double1 = hypergeometricDistribution0.cumulativeProbability(0)
double2 = hypergeometricDistribution0.probability((-647))
double3 = hypergeometricDistribution0.upperCumulativeProbability(1111)
well1024a0 = Well1024a(intArray0)
hypergeometricDistribution1 = HypergeometricDistribution(well1024a0, 2177, 2177, 1780)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (969) must be less than or equal to upper endpoint (154)
hypergeometricDistribution0.cumulativeProbability(969, 154)
} catch(Throwable t) {
verifyOracleException(t)

# Test 26
# --- translated method: test26 ---
jDKRandomGenerator0 = JDKRandomGenerator()
intStream0 = jDKRandomGenerator0.ints(JLong(0))
float0 = jDKRandomGenerator0.nextFloat()
hypergeometricDistribution0 = HypergeometricDistribution(jDKRandomGenerator0, 2, 2, 2)
int0 = hypergeometricDistribution0.sample()
int1 = hypergeometricDistribution0.getPopulationSize()
int2 = hypergeometricDistribution0.getNumberOfSuccesses()
double0 = hypergeometricDistribution0.upperCumulativeProbability(2)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (0) must be less than or equal to upper endpoint (-2,264)
hypergeometricDistribution0.cumulativeProbability(0, (-2264))
} catch(Throwable t) {
verifyOracleException(t)

# Test 98
# --- translated method: test98 ---
int0 = 1087
hypergeometricDistribution0 = HypergeometricDistribution(3499, 1087, 3499)
hypergeometricDistribution0.reseedRandomGenerator(JLong(0))
double0 = hypergeometricDistribution0.getNumericalVariance()
int1 = hypergeometricDistribution0.getSupportLowerBound()
int2 = hypergeometricDistribution0.getSupportLowerBound()
int3 = hypergeometricDistribution0.sample()
int4 = hypergeometricDistribution0.getSupportUpperBound()
double1 = hypergeometricDistribution0.calculateNumericalVariance()
int5 = hypergeometricDistribution0.solveInverseCumulativeProbability(JLong(0), 907, 1087)
int6 = hypergeometricDistribution0.getSampleSize()
double2 = hypergeometricDistribution0.cumulativeProbability(0, 1087)
int7 = hypergeometricDistribution0.getSupportLowerBound()
double3 = hypergeometricDistribution0.upperCumulativeProbability(1087)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (617) must be less than or equal to upper endpoint (-3,171)
hypergeometricDistribution0.cumulativeProbability(617, (-3171))
} catch(Throwable t) {
verifyOracleException(t)

# Test 457
# --- translated method: test457 ---
hypergeometricDistribution0 = HypergeometricDistribution(1247, 63, 63)
int0 = hypergeometricDistribution0.getSupportLowerBound()
int1 = hypergeometricDistribution0.getSupportLowerBound()
int2 = hypergeometricDistribution0.getSupportUpperBound()
int3 = hypergeometricDistribution0.getSupportLowerBound()
hypergeometricDistribution0.reseedRandomGenerator(JLong(4294967295))
double0 = hypergeometricDistribution0.getNumericalVariance()
double1 = hypergeometricDistribution0.cumulativeProbability(63)
double2 = hypergeometricDistribution0.probability(1247)
int4 = hypergeometricDistribution0.getSupportUpperBound()
double3 = hypergeometricDistribution0.cumulativeProbability(0, 0)
double4 = hypergeometricDistribution0.probability((-5258))
int5 = hypergeometricDistribution0.getSampleSize()
int6 = hypergeometricDistribution0.sample()
int7 = hypergeometricDistribution0.getSampleSize()
int8 = hypergeometricDistribution0.getNumberOfSuccesses()
int9 = hypergeometricDistribution0.sample()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (0) must be less than or equal to upper endpoint (-3,759)
hypergeometricDistribution0.cumulativeProbability(0, (-3759))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1248
# --- translated method: test1248 ---
hypergeometricDistribution0 = HypergeometricDistribution(1247, 63, 63)
int0 = hypergeometricDistribution0.getSupportLowerBound()
int1 = hypergeometricDistribution0.getSupportLowerBound()
double0 = hypergeometricDistribution0.probability(63)
int2 = hypergeometricDistribution0.getSupportUpperBound()
int3 = hypergeometricDistribution0.getSupportLowerBound()
double1 = hypergeometricDistribution0.getNumericalVariance()
double2 = hypergeometricDistribution0.probability(1247)
int4 = hypergeometricDistribution0.getSupportUpperBound()
double3 = hypergeometricDistribution0.cumulativeProbability(0, 0)
double4 = hypergeometricDistribution0.probability((-5258))
double5 = hypergeometricDistribution0.upperCumulativeProbability((-720))
int5 = hypergeometricDistribution0.getSampleSize()
int6 = hypergeometricDistribution0.sample()
int7 = hypergeometricDistribution0.getSampleSize()
int8 = hypergeometricDistribution0.getNumberOfSuccesses()
int9 = hypergeometricDistribution0.sample()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (0) must be less than or equal to upper endpoint (-3,759)
hypergeometricDistribution0.cumulativeProbability(0, (-3759))
} catch(Throwable t) {
verifyOracleException(t)

# Test 28
# --- translated method: test28_dup1 ---
hypergeometricDistribution0 = HypergeometricDistribution(1247, 63, 63)
int0 = hypergeometricDistribution0.getSupportLowerBound()
int1 = hypergeometricDistribution0.getSupportLowerBound()
double0 = hypergeometricDistribution0.probability(63)
int2 = hypergeometricDistribution0.getSupportUpperBound()
int3 = hypergeometricDistribution0.getSupportLowerBound()
hypergeometricDistribution0.reseedRandomGenerator(JLong(4294967295))
double1 = hypergeometricDistribution0.getNumericalVariance()
double2 = hypergeometricDistribution0.cumulativeProbability(63)
double3 = hypergeometricDistribution0.probability(1247)
int4 = hypergeometricDistribution0.getSupportUpperBound()
double4 = hypergeometricDistribution0.cumulativeProbability(0, 0)
double5 = hypergeometricDistribution0.probability((-5258))
double6 = hypergeometricDistribution0.upperCumulativeProbability((-720))
int5 = hypergeometricDistribution0.getSampleSize()
int6 = hypergeometricDistribution0.sample()
int7 = hypergeometricDistribution0.getSampleSize()
int8 = hypergeometricDistribution0.getNumberOfSuccesses()
int9 = hypergeometricDistribution0.sample()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (0) must be less than or equal to upper endpoint (-3,759)
hypergeometricDistribution0.cumulativeProbability(0, (-3759))
} catch(Throwable t) {
verifyOracleException(t)

# Test 98
# --- translated method: test98_dup1 ---
hypergeometricDistribution0 = HypergeometricDistribution(624, 0, 516)
int0 = hypergeometricDistribution0.sample()
int1 = hypergeometricDistribution0.getPopulationSize()
int2 = hypergeometricDistribution0.getSupportUpperBound()
int3 = hypergeometricDistribution0.getSupportUpperBound()
intArray0 = hypergeometricDistribution0.sample(2)
int4 = hypergeometricDistribution0.sample()
int5 = hypergeometricDistribution0.getSupportUpperBound()
double0 = hypergeometricDistribution0.cumulativeProbability(4267)
int6 = hypergeometricDistribution0.solveInverseCumulativeProbability((-1.4015110811648513E195), 1373, 0)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (624) must be less than or equal to upper endpoint (-72)
hypergeometricDistribution0.cumulativeProbability(624, (-72))
} catch(Throwable t) {
verifyOracleException(t)

# Test 72
# --- translated method: test72_dup1 ---
hypergeometricDistribution0 = HypergeometricDistribution(217, 2, 0)
double0 = hypergeometricDistribution0.getNumericalVariance()
intArray0 = hypergeometricDistribution0.sample(1107)
double1 = hypergeometricDistribution0.upperCumulativeProbability(2)
int0 = hypergeometricDistribution0.getSupportLowerBound()
double2 = hypergeometricDistribution0.cumulativeProbability(2424)
int1 = hypergeometricDistribution0.getSampleSize()
double3 = hypergeometricDistribution0.getNumericalVariance()
double4 = hypergeometricDistribution0.probability(2)
double5 = hypergeometricDistribution0.cumulativeProbability(0)
int2 = hypergeometricDistribution0.getSampleSize()
int3 = hypergeometricDistribution0.getPopulationSize()
int4 = hypergeometricDistribution0.getSupportUpperBound()
int5 = 0
hypergeometricDistribution0.reseedRandomGenerator((JLong(-1606)))
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (217) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(217, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 40
# --- translated method: test40 ---
int0 = 4183
hypergeometricDistribution0 = HypergeometricDistribution(4183, 4183, 4183)
double0 = hypergeometricDistribution0.getNumericalVariance()
double1 = hypergeometricDistribution0.probability(4183)
double2 = hypergeometricDistribution0.upperCumulativeProbability(4183)
double3 = hypergeometricDistribution0.cumulativeProbability((-1203))
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,741) must be less than or equal to upper endpoint (-1,203)
hypergeometricDistribution0.cumulativeProbability(1741, (-1203))
} catch(Throwable t) {
verifyOracleException(t)

# Test 96
# --- translated method: test96 ---
hypergeometricDistribution0 = HypergeometricDistribution(1628, 0, 1628)
int0 = hypergeometricDistribution0.sample()
int1 = hypergeometricDistribution0.getSupportLowerBound()
int2 = hypergeometricDistribution0.getSampleSize()
double0 = hypergeometricDistribution0.probability(0)
int3 = hypergeometricDistribution0.sample()
double1 = hypergeometricDistribution0.cumulativeProbability((-1943), (-1943))
int4 = hypergeometricDistribution0.solveInverseCumulativeProbability((-2891.9699375), 0, 1628)
double2 = hypergeometricDistribution0.probability(0)
int5 = hypergeometricDistribution0.getSampleSize()
hypergeometricDistribution0.reseedRandomGenerator(1628)
double3 = hypergeometricDistribution0.getNumericalVariance()
hypergeometricDistribution0.reseedRandomGenerator(1628)
double4 = hypergeometricDistribution0.getNumericalVariance()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,419) must be less than or equal to upper endpoint (605)
hypergeometricDistribution0.cumulativeProbability(1419, 605)
} catch(Throwable t) {
verifyOracleException(t)

# Test 18
# --- translated method: test18 ---
int0 = 1
hypergeometricDistribution0 = HypergeometricDistribution(1, 1, 0)
int1 = hypergeometricDistribution0.solveInverseCumulativeProbability(6170.6616688, 0, 0)
double0 = hypergeometricDistribution0.cumulativeProbability(1)
int2 = hypergeometricDistribution0.getSupportUpperBound()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (0) must be less than or equal to upper endpoint (-1,615)
hypergeometricDistribution0.cumulativeProbability(0, (-1615))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1929
# --- translated method: test1929 ---
intArray0 = JArrayJObject((9), JClass("JInt"))
intArray0[0] = 2839
intArray0[1] = 2839
intArray0[2] = 2839
intArray0[3] = 2839
intArray0[4] = 638
intArray0[5] = 638
intArray0[6] = 638
intArray0[7] = 2839
intArray0[8] = 638
well44497b0 = Well44497b(intArray0)
float0 = well44497b0.nextFloat()
hypergeometricDistribution0 = HypergeometricDistribution(2839, 1, 638)
int0 = hypergeometricDistribution0.sample()
int1 = hypergeometricDistribution0.getPopulationSize()
well44497b0.setSeed(JLong(2839))
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (2,839) must be less than or equal to upper endpoint (330)
hypergeometricDistribution0.cumulativeProbability(2839, 330)
} catch(Throwable t) {
verifyOracleException(t)

# Test 72
# --- translated method: test72_dup2 ---
hypergeometricDistribution0 = HypergeometricDistribution(JObject(None, JClass("org.apache.commons.math3.random.RandomGenerator")), 12, 12, 12)
int0 = 0
double0 = hypergeometricDistribution0.cumulativeProbability(0, 0)
double1 = hypergeometricDistribution0.getNumericalVariance()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (-1) must be less than or equal to upper endpoint (-891)
hypergeometricDistribution0.cumulativeProbability((-1), (-891))
} catch(Throwable t) {
verifyOracleException(t)

# Test 64
# --- translated method: test64 ---
int0 = 1
hypergeometricDistribution0 = HypergeometricDistribution(2847, 1, 1)
double0 = hypergeometricDistribution0.getNumericalVariance()
int1 = hypergeometricDistribution0.getSupportUpperBound()
int2 = hypergeometricDistribution0.inverseCumulativeProbability(0.0)
int3 = hypergeometricDistribution0.getNumberOfSuccesses()
hypergeometricDistribution0.reseedRandomGenerator(2847)
double1 = hypergeometricDistribution0.probability(2847)
hypergeometricDistribution0.reseedRandomGenerator(JLong(0))
int4 = hypergeometricDistribution0.getSupportLowerBound()
double2 = hypergeometricDistribution0.calculateNumericalVariance()
int5 = hypergeometricDistribution0.sample()
double3 = hypergeometricDistribution0.upperCumulativeProbability(0)
double4 = hypergeometricDistribution0.getNumericalMean()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,357) must be less than or equal to upper endpoint (-1,373)
hypergeometricDistribution0.cumulativeProbability(1357, (-1373))
} catch(Throwable t) {
verifyOracleException(t)

# Test 34
# --- translated method: test34_dup1 ---
int0 = 1933
hypergeometricDistribution0 = HypergeometricDistribution(1933, 0, 0)
int1 = hypergeometricDistribution0.inverseCumulativeProbability(0)
double0 = hypergeometricDistribution0.cumulativeProbability(1933, 1933)
hypergeometricDistribution0.reseedRandomGenerator(302)
intArray0 = hypergeometricDistribution0.sample(302)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,933) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(1933, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 22
# --- translated method: test22 ---
well19937a0 = Well19937a()
int0 = 2919
int1 = well19937a0.nextInt()
hypergeometricDistribution0 = HypergeometricDistribution(well19937a0, 2919, 0, 2919)
int2 = hypergeometricDistribution0.getSupportUpperBound()
long0 = well19937a0.nextLong(JLong(4294967295))
int3 = hypergeometricDistribution0.solveInverseCumulativeProbability(0, (-665010286), (-376))
int4 = hypergeometricDistribution0.getPopulationSize()
double0 = hypergeometricDistribution0.probability(0)
well19937a0.clear()
int5 = (-2508)
int6 = hypergeometricDistribution0.sample()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (2,919) must be less than or equal to upper endpoint (139)
hypergeometricDistribution0.cumulativeProbability(2919, 139)
} catch(Throwable t) {
verifyOracleException(t)

# Test 398
# --- translated method: test398 ---
hypergeometricDistribution0 = HypergeometricDistribution(JObject(None, JClass("org.apache.commons.math3.random.RandomGenerator")), 12, 12, 12)
int0 = 0
double0 = hypergeometricDistribution0.cumulativeProbability(0)
double1 = hypergeometricDistribution0.cumulativeProbability(0)
int1 = hypergeometricDistribution0.getSupportUpperBound()
double2 = hypergeometricDistribution0.cumulativeProbability(490)
double3 = hypergeometricDistribution0.getNumericalMean()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (12) must be less than or equal to upper endpoint (2)
hypergeometricDistribution0.cumulativeProbability(12, 2)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3557
# --- translated method: test3557 ---
hypergeometricDistribution0 = HypergeometricDistribution(1015, 909, 412)
int0 = hypergeometricDistribution0.inverseCumulativeProbability(0.0)
hypergeometricDistribution0.reseedRandomGenerator(1015)
double0 = hypergeometricDistribution0.calculateNumericalVariance()
int1 = hypergeometricDistribution0.sample()
double1 = hypergeometricDistribution0.getNumericalMean()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (-873) must be less than or equal to upper endpoint (-4,669)
hypergeometricDistribution0.cumulativeProbability((-873), (-4669))
} catch(Throwable t) {
verifyOracleException(t)

# Test 66
# --- translated method: test66 ---
int0 = 656
hypergeometricDistribution0 = HypergeometricDistribution(656, 656, 656)
int1 = hypergeometricDistribution0.sample()
int2 = 689
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (689) must be less than or equal to upper endpoint (656)
hypergeometricDistribution0.cumulativeProbability(689, 656)
} catch(Throwable t) {
verifyOracleException(t)

# Test 36
# --- translated method: test36_dup1 ---
int0 = 2
well1024a0 = Well1024a(2)
int1 = 0
double0 = well1024a0.nextGaussian()
hypergeometricDistribution0 = HypergeometricDistribution(well1024a0, 2, 0, 2)
int2 = hypergeometricDistribution0.getSupportLowerBound()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (2) must be less than or equal to upper endpoint (1)
hypergeometricDistribution0.cumulativeProbability(2, 1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 6
# --- translated method: test6_dup1 ---
int0 = 3512
hypergeometricDistribution0 = HypergeometricDistribution(3512, 3512, 3512)
int1 = hypergeometricDistribution0.getSupportUpperBound()
int2 = 310
double0 = hypergeometricDistribution0.cumulativeProbability(310)
int3 = hypergeometricDistribution0.getSupportUpperBound()
double1 = hypergeometricDistribution0.upperCumulativeProbability(3512)
int4 = hypergeometricDistribution0.getSupportLowerBound()
int5 = (-696)
double2 = hypergeometricDistribution0.cumulativeProbability(0, 2812)
int6 = hypergeometricDistribution0.solveInverseCumulativeProbability((-4924.4734403), 2, 310)
double3 = hypergeometricDistribution0.getNumericalVariance()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (0) must be less than or equal to upper endpoint (-1)
hypergeometricDistribution0.cumulativeProbability(0, (-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 10
# --- translated method: test10_dup1 ---
long0 = (JLong(-1))
iSAACRandom0 = ISAACRandom((JLong(-1)))
int0 = 2789
hypergeometricDistribution0 = HypergeometricDistribution(iSAACRandom0, 2789, 981, 981)
double0 = hypergeometricDistribution0.getNumericalVariance()
iSAACRandom0.setSeed(JLong(0))
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (2,789) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(2789, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 12551
# --- translated method: test12551 ---
int0 = 335
hypergeometricDistribution0 = HypergeometricDistribution(335, 335, 335)
double0 = hypergeometricDistribution0.getNumericalVariance()
double1 = hypergeometricDistribution0.getNumericalVariance()
double2 = hypergeometricDistribution0.upperCumulativeProbability(0)
hypergeometricDistribution0.reseedRandomGenerator(JLong(2050))
int1 = hypergeometricDistribution0.getSupportUpperBound()
double3 = hypergeometricDistribution0.getNumericalMean()
int2 = hypergeometricDistribution0.getSupportLowerBound()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (335) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(335, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 12550
# --- translated method: test12550 ---
hypergeometricDistribution0 = HypergeometricDistribution(335, 335, 335)
double0 = hypergeometricDistribution0.getNumericalVariance()
double1 = hypergeometricDistribution0.getNumericalVariance()
double2 = hypergeometricDistribution0.upperCumulativeProbability(0)
hypergeometricDistribution0.reseedRandomGenerator(JLong(2050))
int0 = hypergeometricDistribution0.getSupportUpperBound()
double3 = hypergeometricDistribution0.getNumericalMean()
int1 = hypergeometricDistribution0.getSupportLowerBound()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (335) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(335, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 12418
# --- translated method: test12418 ---
int0 = 335
hypergeometricDistribution0 = HypergeometricDistribution(335, 335, 335)
double0 = hypergeometricDistribution0.getNumericalVariance()
int1 = 0
double1 = hypergeometricDistribution0.upperCumulativeProbability((-137))
double2 = hypergeometricDistribution0.upperCumulativeProbability(0)
hypergeometricDistribution0.reseedRandomGenerator(JLong(2050))
int2 = hypergeometricDistribution0.getSupportUpperBound()
double3 = hypergeometricDistribution0.getNumericalMean()
int3 = hypergeometricDistribution0.getSupportLowerBound()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (335) must be less than or equal to upper endpoint (17)
hypergeometricDistribution0.cumulativeProbability(335, 17)
} catch(Throwable t) {
verifyOracleException(t)

# Test 8122
# --- translated method: test8122 ---
hypergeometricDistribution0 = HypergeometricDistribution(335, 335, 335)
double0 = hypergeometricDistribution0.getNumericalVariance()
double1 = hypergeometricDistribution0.getNumericalVariance()
double2 = hypergeometricDistribution0.upperCumulativeProbability(0)
hypergeometricDistribution0.reseedRandomGenerator(JLong(2050))
int0 = hypergeometricDistribution0.getSupportUpperBound()
double3 = hypergeometricDistribution0.getNumericalMean()
int1 = hypergeometricDistribution0.getSupportLowerBound()
int2 = 0
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (335) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(335, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4
# --- translated method: test4 ---
int0 = 0
int1 = 1108
hypergeometricDistribution0 = HypergeometricDistribution(1304, 0, 1108)
double0 = hypergeometricDistribution0.probability(0)
double1 = hypergeometricDistribution0.probability(0)
int2 = hypergeometricDistribution0.sample()
int3 = hypergeometricDistribution0.sample()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,108) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(1108, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 263
# --- translated method: test263 ---
well19937a0 = Well19937a()
hypergeometricDistribution0 = HypergeometricDistribution(well19937a0, 346, 346, 18)
double0 = hypergeometricDistribution0.getNumericalVariance()
double1 = hypergeometricDistribution0.calculateNumericalVariance()
double2 = hypergeometricDistribution0.getNumericalMean()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (346) must be less than or equal to upper endpoint (-475)
hypergeometricDistribution0.cumulativeProbability(346, (-475))
} catch(Throwable t) {
verifyOracleException(t)

# Test 20
# --- translated method: test20_dup1 ---
well19937a0 = Well19937a()
hypergeometricDistribution0 = HypergeometricDistribution(well19937a0, 346, 346, 0)
double0 = hypergeometricDistribution0.getNumericalVariance()
double1 = hypergeometricDistribution0.calculateNumericalVariance()
double2 = hypergeometricDistribution0.getNumericalMean()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (346) must be less than or equal to upper endpoint (-475)
hypergeometricDistribution0.cumulativeProbability(346, (-475))
} catch(Throwable t) {
verifyOracleException(t)

# Test 3410
# --- translated method: test3410 ---
int0 = 193
hypergeometricDistribution0 = HypergeometricDistribution(193, 193, 193)
double0 = hypergeometricDistribution0.cumulativeProbability(1047)
double1 = hypergeometricDistribution0.getNumericalMean()
int1 = hypergeometricDistribution0.inverseCumulativeProbability(0.0)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (193) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(193, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3352
# --- translated method: test3352 ---
hypergeometricDistribution0 = HypergeometricDistribution(193, 193, 193)
int0 = 1047
double0 = hypergeometricDistribution0.cumulativeProbability(1047)
double1 = hypergeometricDistribution0.getNumericalMean()
double2 = hypergeometricDistribution0.cumulativeProbability(1047)
int1 = hypergeometricDistribution0.inverseCumulativeProbability(0.0)
double3 = hypergeometricDistribution0.upperCumulativeProbability(193)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (193) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(193, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2792
# --- translated method: test2792 ---
hypergeometricDistribution0 = HypergeometricDistribution(193, 193, 193)
int0 = 1047
double0 = hypergeometricDistribution0.cumulativeProbability(1047)
double1 = hypergeometricDistribution0.getNumericalMean()
int1 = hypergeometricDistribution0.inverseCumulativeProbability(0.0)
double2 = hypergeometricDistribution0.upperCumulativeProbability(193)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (193) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(193, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 30
# --- translated method: test30_dup1 ---
int0 = 193
hypergeometricDistribution0 = HypergeometricDistribution(193, 193, 193)
double0 = hypergeometricDistribution0.cumulativeProbability(1085)
int1 = hypergeometricDistribution0.inverseCumulativeProbability(0.0)
double1 = hypergeometricDistribution0.upperCumulativeProbability(193)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (193) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(193, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 96
# --- translated method: test96_dup1 ---
int0 = 191
hypergeometricDistribution0 = HypergeometricDistribution(191, 191, 191)
double0 = hypergeometricDistribution0.getNumericalVariance()
double1 = hypergeometricDistribution0.cumulativeProbability(191)
double2 = hypergeometricDistribution0.probability(1273)
double3 = hypergeometricDistribution0.getNumericalMean()
int1 = hypergeometricDistribution0.getSupportLowerBound()
int2 = hypergeometricDistribution0.getSupportUpperBound()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (191) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(191, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 300
# --- translated method: test300 ---
int0 = 2004
hypergeometricDistribution0 = HypergeometricDistribution(2004, 2004, 2004)
int1 = hypergeometricDistribution0.getSupportUpperBound()
int2 = (-1425)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (2,004) must be less than or equal to upper endpoint (-1,425)
hypergeometricDistribution0.cumulativeProbability(2004, (-1425))
} catch(Throwable t) {
verifyOracleException(t)

# Test 452
# --- translated method: test452 ---
int0 = 696
hypergeometricDistribution0 = HypergeometricDistribution(696, 260, 696)
int1 = hypergeometricDistribution0.sample()
double0 = hypergeometricDistribution0.cumulativeProbability((-681))
double1 = hypergeometricDistribution0.getNumericalVariance()
double2 = hypergeometricDistribution0.upperCumulativeProbability(696)
double3 = hypergeometricDistribution0.getNumericalMean()
double4 = hypergeometricDistribution0.calculateNumericalVariance()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (260) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(260, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1268
# --- translated method: test1268 ---
int0 = 0
hypergeometricDistribution0 = HypergeometricDistribution(262, 1, 0)
double0 = hypergeometricDistribution0.getNumericalVariance()
double1 = hypergeometricDistribution0.getNumericalVariance()
int1 = hypergeometricDistribution0.sample()
double2 = hypergeometricDistribution0.getNumericalVariance()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (512) must be less than or equal to upper endpoint (-1,714)
hypergeometricDistribution0.cumulativeProbability(512, (-1714))
} catch(Throwable t) {
verifyOracleException(t)

# Test 10
# --- translated method: test10_dup2 ---
int0 = 538
hypergeometricDistribution0 = HypergeometricDistribution(538, 538, 0)
int1 = hypergeometricDistribution0.solveInverseCumulativeProbability(0, 0, 0)
int2 = 0
int3 = hypergeometricDistribution0.getSupportLowerBound()
hypergeometricDistribution0.reseedRandomGenerator(0)
int4 = hypergeometricDistribution0.solveInverseCumulativeProbability(0.0, 0, 0)
int5 = (-1233)
double0 = hypergeometricDistribution0.upperCumulativeProbability((-1233))
double1 = hypergeometricDistribution0.cumulativeProbability(0, 0)
double2 = hypergeometricDistribution0.cumulativeProbability(0)
int6 = hypergeometricDistribution0.getSampleSize()
boolean0 = hypergeometricDistribution0.isSupportConnected()
int7 = hypergeometricDistribution0.getSupportUpperBound()
double3 = hypergeometricDistribution0.probability(0)
int8 = hypergeometricDistribution0.sample()
int9 = hypergeometricDistribution0.getSampleSize()
double4 = hypergeometricDistribution0.cumulativeProbability(0)
int10 = (-156)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (0) must be less than or equal to upper endpoint (-156)
hypergeometricDistribution0.cumulativeProbability(0, (-156))
} catch(Throwable t) {
verifyOracleException(t)

# Test 18
# --- translated method: test18_dup1 ---
hypergeometricDistribution0 = HypergeometricDistribution(212, 212, 212)
int0 = hypergeometricDistribution0.getSupportUpperBound()
int1 = hypergeometricDistribution0.getSupportLowerBound()
double0 = hypergeometricDistribution0.cumulativeProbability(212)
double1 = hypergeometricDistribution0.probability(0)
double2 = hypergeometricDistribution0.probability(212)
double3 = hypergeometricDistribution0.getNumericalVariance()
int2 = hypergeometricDistribution0.getPopulationSize()
int3 = hypergeometricDistribution0.getSupportLowerBound()
int4 = hypergeometricDistribution0.getPopulationSize()
int5 = hypergeometricDistribution0.getSampleSize()
int6 = hypergeometricDistribution0.getNumberOfSuccesses()
double4 = hypergeometricDistribution0.cumulativeProbability(0, 212)
double5 = hypergeometricDistribution0.cumulativeProbability(212)
double6 = hypergeometricDistribution0.cumulativeProbability(212)
int7 = hypergeometricDistribution0.getSampleSize()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (212) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(212, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 76
# --- translated method: test76 ---
intArray0 = JArrayJObject((0), JClass("JInt"))
well1024a0 = Well1024a(intArray0)
int0 = 401
int1 = well1024a0.nextInt()
hypergeometricDistribution0 = HypergeometricDistribution(well1024a0, 833, 833, 401)
double0 = hypergeometricDistribution0.cumulativeProbability(669)
int2 = hypergeometricDistribution0.sample()
double1 = hypergeometricDistribution0.getNumericalVariance()
well1024a0.setSeed(1354774926)
int3 = hypergeometricDistribution0.sample()
double2 = hypergeometricDistribution0.getNumericalMean()
double3 = hypergeometricDistribution0.getNumericalVariance()
int4 = hypergeometricDistribution0.getPopulationSize()
double4 = hypergeometricDistribution0.cumulativeProbability(1433, 1433)
int5 = hypergeometricDistribution0.getSupportLowerBound()
double5 = hypergeometricDistribution0.probability(0)
int6 = hypergeometricDistribution0.getSupportUpperBound()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (833) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(833, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1097
# --- translated method: test1097 ---
int0 = 1373
hypergeometricDistribution0 = HypergeometricDistribution(1042, 804, 1013)
hypergeometricDistribution0.reseedRandomGenerator(JLong(1423))
int1 = hypergeometricDistribution0.sample()
double0 = hypergeometricDistribution0.probability(1373)
int2 = hypergeometricDistribution0.getSupportLowerBound()
double1 = hypergeometricDistribution0.upperCumulativeProbability(1413)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (2,902) must be less than or equal to upper endpoint (-3,377)
hypergeometricDistribution0.cumulativeProbability(2902, (-3377))
} catch(Throwable t) {
verifyOracleException(t)

# Test 52
# --- translated method: test52 ---
hypergeometricDistribution0 = HypergeometricDistribution(848, 848, 848)
int0 = hypergeometricDistribution0.solveInverseCumulativeProbability(848, 848, 848)
double0 = hypergeometricDistribution0.cumulativeProbability(0)
double1 = hypergeometricDistribution0.calculateNumericalVariance()
int1 = 0
double2 = hypergeometricDistribution0.probability(0)
double3 = hypergeometricDistribution0.probability(0)
int2 = hypergeometricDistribution0.getSampleSize()
double4 = hypergeometricDistribution0.probability(848)
double5 = hypergeometricDistribution0.getNumericalVariance()
double6 = hypergeometricDistribution0.cumulativeProbability(848)
int3 = hypergeometricDistribution0.getSupportLowerBound()
int4 = hypergeometricDistribution0.sample()
double7 = hypergeometricDistribution0.cumulativeProbability(848)
intArray0 = hypergeometricDistribution0.sample(848)
int5 = hypergeometricDistribution0.getSupportUpperBound()
int6 = hypergeometricDistribution0.getSupportUpperBound()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,268) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(1268, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 18
# --- translated method: test18_dup2 ---
well512a0 = Well512a()
int0 = 2
int1 = well512a0.nextInt(2)
double0 = well512a0.nextGaussian()
boolean0 = well512a0.nextBoolean()
hypergeometricDistribution0 = HypergeometricDistribution(well512a0, 839, 839, 839)
hypergeometricDistribution0.reseedRandomGenerator(839)
intArray0 = hypergeometricDistribution0.sample(1)
boolean1 = hypergeometricDistribution0.isSupportConnected()
int2 = hypergeometricDistribution0.getSupportUpperBound()
int3 = hypergeometricDistribution0.getSupportUpperBound()
int4 = hypergeometricDistribution0.getSupportLowerBound()
boolean2 = hypergeometricDistribution0.isSupportConnected()
int5 = hypergeometricDistribution0.getNumberOfSuccesses()
double1 = hypergeometricDistribution0.upperCumulativeProbability(1352)
hypergeometricDistribution0.reseedRandomGenerator(839)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,352) must be less than or equal to upper endpoint (-1,824)
hypergeometricDistribution0.cumulativeProbability(1352, (-1824))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1065
# --- translated method: test1065 ---
int0 = 1562
hypergeometricDistribution0 = HypergeometricDistribution(1562, 2, 2)
int1 = hypergeometricDistribution0.getNumberOfSuccesses()
int2 = hypergeometricDistribution0.getPopulationSize()
int3 = hypergeometricDistribution0.sample()
double0 = hypergeometricDistribution0.upperCumulativeProbability(2)
int4 = hypergeometricDistribution0.getSupportUpperBound()
int5 = hypergeometricDistribution0.getSupportUpperBound()
int6 = hypergeometricDistribution0.getSupportUpperBound()
int7 = (-1)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (2) must be less than or equal to upper endpoint (-1)
hypergeometricDistribution0.cumulativeProbability(2, (-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1272
# --- translated method: test1272_dup1 ---
iSAACRandom0 = ISAACRandom(1657)
hypergeometricDistribution0 = HypergeometricDistribution(iSAACRandom0, 1657, 405, 164)
double0 = hypergeometricDistribution0.upperCumulativeProbability((-795))
int0 = hypergeometricDistribution0.getSupportUpperBound()
int1 = hypergeometricDistribution0.sample()
int2 = hypergeometricDistribution0.getPopulationSize()
mersenneTwister0 = MersenneTwister(405)
mersenneTwister0.clear()
byteArray0 = JArrayJObject((0), JClass("JByte"))
mersenneTwister0.nextBytes(byteArray0)
int3 = hypergeometricDistribution0.getSupportLowerBound()
int4 = hypergeometricDistribution0.getSampleSize()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (401) must be less than or equal to upper endpoint (-848)
hypergeometricDistribution0.cumulativeProbability(401, (-848))
} catch(Throwable t) {
verifyOracleException(t)

# Test 46
# --- translated method: test46 ---
mersenneTwister0 = MersenneTwister()
int0 = 1657
hypergeometricDistribution0 = HypergeometricDistribution(mersenneTwister0, 1657, 1657, 0)
double0 = hypergeometricDistribution0.upperCumulativeProbability(1657)
int1 = hypergeometricDistribution0.getSupportUpperBound()
int2 = hypergeometricDistribution0.sample()
int3 = hypergeometricDistribution0.getPopulationSize()
mersenneTwister0.clear()
int4 = hypergeometricDistribution0.getSupportLowerBound()
int5 = hypergeometricDistribution0.getSampleSize()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,657) must be less than or equal to upper endpoint (105)
hypergeometricDistribution0.cumulativeProbability(1657, 105)
} catch(Throwable t) {
verifyOracleException(t)

# Test 55
# --- translated method: test55 ---
int0 = 1240
hypergeometricDistribution0 = HypergeometricDistribution(1240, 1240, 1240)
int1 = hypergeometricDistribution0.getSupportLowerBound()
double0 = hypergeometricDistribution0.cumulativeProbability((-949), 1240)
long0 = JLong(0)
int2 = hypergeometricDistribution0.getSupportLowerBound()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,501) must be less than or equal to upper endpoint (1,240)
hypergeometricDistribution0.cumulativeProbability(1501, 1240)
} catch(Throwable t) {
verifyOracleException(t)

# Test 500
# --- translated method: test500 ---
int0 = 1187
hypergeometricDistribution0 = HypergeometricDistribution(1187, 1187, 1187)
double0 = hypergeometricDistribution0.cumulativeProbability(1187, 1187)
hypergeometricDistribution0.reseedRandomGenerator(1187)
long0 = JLong(1416)
double1 = 544.0
int1 = hypergeometricDistribution0.sample()
int2 = 0
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,621) must be less than or equal to upper endpoint (1,187)
hypergeometricDistribution0.cumulativeProbability(1621, 1187)
} catch(Throwable t) {
verifyOracleException(t)

# Test 87
# --- translated method: test87 ---
int0 = 0
hypergeometricDistribution0 = HypergeometricDistribution(JObject(None, JClass("org.apache.commons.math3.random.RandomGenerator")), 1, 0, 0)
int1 = hypergeometricDistribution0.solveInverseCumulativeProbability(1, 1, 1)
boolean0 = hypergeometricDistribution0.isSupportConnected()
int2 = hypergeometricDistribution0.getNumberOfSuccesses()
int3 = hypergeometricDistribution0.getSupportLowerBound()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (365) must be less than or equal to upper endpoint (1)
hypergeometricDistribution0.cumulativeProbability(365, 1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 5
# --- translated method: test5 ---
hypergeometricDistribution0 = HypergeometricDistribution(1, 0, 0)
int0 = hypergeometricDistribution0.getSupportUpperBound()
double0 = hypergeometricDistribution0.probability(0)
double1 = hypergeometricDistribution0.cumulativeProbability((-2542), 0)
int1 = hypergeometricDistribution0.solveInverseCumulativeProbability(0.0, 1, 1)
double2 = hypergeometricDistribution0.upperCumulativeProbability(0)
int2 = hypergeometricDistribution0.getSupportUpperBound()
double3 = hypergeometricDistribution0.getNumericalVariance()
double4 = hypergeometricDistribution0.upperCumulativeProbability(0)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (0) must be less than or equal to upper endpoint (-2,542)
hypergeometricDistribution0.cumulativeProbability(0, (-2542))
} catch(Throwable t) {
verifyOracleException(t)

# Test 59
# --- translated method: test59 ---
int0 = 1779
hypergeometricDistribution0 = HypergeometricDistribution(JObject(None, JClass("org.apache.commons.math3.random.RandomGenerator")), 1779, 1779, 1779)
double0 = hypergeometricDistribution0.getNumericalVariance()
int1 = hypergeometricDistribution0.getSupportLowerBound()
int2 = hypergeometricDistribution0.getPopulationSize()
int3 = hypergeometricDistribution0.solveInverseCumulativeProbability(0.0, 1779, 0)
int4 = hypergeometricDistribution0.getSupportUpperBound()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,779) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(1779, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 11
# --- translated method: test11 ---
hypergeometricDistribution0 = HypergeometricDistribution(1, 0, 0)
double0 = hypergeometricDistribution0.probability(0)
int0 = hypergeometricDistribution0.getSupportLowerBound()
double1 = hypergeometricDistribution0.upperCumulativeProbability(0)
int1 = hypergeometricDistribution0.sample()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (-265) must be less than or equal to upper endpoint (-849)
hypergeometricDistribution0.cumulativeProbability((-265), (-849))
} catch(Throwable t) {
verifyOracleException(t)

# Test 44
# --- translated method: test44 ---
int0 = 266
hypergeometricDistribution0 = HypergeometricDistribution(266, 266, 266)
double0 = hypergeometricDistribution0.cumulativeProbability(266)
int1 = 91
intArray0 = hypergeometricDistribution0.sample(91)
int2 = (-879)
double1 = 0.0
int3 = (-2147)
double2 = hypergeometricDistribution0.probability(1485)
int4 = (-2313)
int5 = hypergeometricDistribution0.solveInverseCumulativeProbability(0.0, 91, 0)
double3 = hypergeometricDistribution0.upperCumulativeProbability((-2147))
double4 = hypergeometricDistribution0.probability(266)
int6 = hypergeometricDistribution0.solveInverseCumulativeProbability(266, 0, 0)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (0) must be less than or equal to upper endpoint (-2,313)
hypergeometricDistribution0.cumulativeProbability(0, (-2313))
} catch(Throwable t) {
verifyOracleException(t)

# Test 59
# --- translated method: test59_dup1 ---
hypergeometricDistribution0 = HypergeometricDistribution(1260, 0, 1260)
double0 = hypergeometricDistribution0.cumulativeProbability(0)
double1 = hypergeometricDistribution0.upperCumulativeProbability(1)
int0 = hypergeometricDistribution0.inverseCumulativeProbability(1.0)
double2 = hypergeometricDistribution0.upperCumulativeProbability(0)
double3 = hypergeometricDistribution0.cumulativeProbability(0, 0)
hypergeometricDistribution0.reseedRandomGenerator(JLong(2819561105158720014))
hypergeometricDistribution0.reseedRandomGenerator(0)
int1 = hypergeometricDistribution0.solveInverseCumulativeProbability(1260, 0, 0)
double4 = hypergeometricDistribution0.cumulativeProbability(0)
int2 = hypergeometricDistribution0.getSampleSize()
int3 = hypergeometricDistribution0.getNumberOfSuccesses()
int4 = hypergeometricDistribution0.sample()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,260) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(1260, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 23
# --- translated method: test23 ---
int0 = 2623
hypergeometricDistribution0 = HypergeometricDistribution(2623, 2623, 2623)
double0 = hypergeometricDistribution0.probability(2623)
double1 = hypergeometricDistribution0.probability((-76))
int1 = (-2865)
double2 = hypergeometricDistribution0.getNumericalVariance()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (2,623) must be less than or equal to upper endpoint (-2,865)
hypergeometricDistribution0.cumulativeProbability(2623, (-2865))
} catch(Throwable t) {
verifyOracleException(t)

# Test 858
# --- translated method: test858 ---
intArray0 = JArrayJObject((7), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 99
intArray0[2] = 0
intArray0[3] = 552
iSAACRandom0 = ISAACRandom(JLong(0))
hypergeometricDistribution0 = HypergeometricDistribution(iSAACRandom0, 1289, 99, 0)
double0 = hypergeometricDistribution0.cumulativeProbability(99)
int0 = hypergeometricDistribution0.sample()
double1 = hypergeometricDistribution0.cumulativeProbability((-1846))
double2 = hypergeometricDistribution0.calculateNumericalVariance()
intArray1 = JArrayJObject((3), JClass("JInt"))
intArray1[0] = 99
intArray1[1] = 0
intArray1[2] = 3755
well44497b0 = Well44497b(intArray1)
double3 = well44497b0.nextDouble()
double4 = hypergeometricDistribution0.getNumericalVariance()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (2,638) must be less than or equal to upper endpoint (1,883)
hypergeometricDistribution0.cumulativeProbability(2638, 1883)
} catch(Throwable t) {
verifyOracleException(t)

# Test 55
# --- translated method: test55_dup1 ---
well44497a0 = Well44497a()
float0 = well44497a0.nextFloat()
int0 = 1515
hypergeometricDistribution0 = HypergeometricDistribution(well44497a0, 1515, 1515, 0)
double0 = hypergeometricDistribution0.calculateNumericalVariance()
int1 = 0
int2 = hypergeometricDistribution0.getSupportLowerBound()
double1 = hypergeometricDistribution0.cumulativeProbability(0, 0)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,069) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(1069, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1076
# --- translated method: test1076 ---
well1024a0 = Well1024a(48)
hypergeometricDistribution0 = HypergeometricDistribution(48, 48, 0)
double0 = well1024a0.nextGaussian()
int0 = hypergeometricDistribution0.sample()
double1 = hypergeometricDistribution0.getNumericalVariance()
float0 = well1024a0.nextFloat()
int1 = 1159
double2 = hypergeometricDistribution0.upperCumulativeProbability(1159)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,159) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(1159, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1235
# --- translated method: test1235 ---
int0 = 105
int1 = 0
hypergeometricDistribution0 = HypergeometricDistribution(105, 0, 0)
int2 = hypergeometricDistribution0.sample()
hypergeometricDistribution0.reseedRandomGenerator(0)
hypergeometricDistribution0.reseedRandomGenerator(0)
int3 = hypergeometricDistribution0.getSupportLowerBound()
double0 = hypergeometricDistribution0.probability(4096)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,675) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(1675, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1178
# --- translated method: test1178 ---
well44497b0 = Well44497b(570)
well512a0 = Well512a(JLong(1052))
byteArray0 = JArrayJObject((0), JClass("JByte"))
well512a0.nextBytes(byteArray0)
double0 = well512a0.nextDouble()
hypergeometricDistribution0 = HypergeometricDistribution(4253915, 1746, 1746)
int0 = hypergeometricDistribution0.solveInverseCumulativeProbability(1746, 4253915, 1052)
double1 = hypergeometricDistribution0.probability(4253915)
double2 = hypergeometricDistribution0.cumulativeProbability(570)
int1 = hypergeometricDistribution0.getSupportLowerBound()
double3 = hypergeometricDistribution0.getNumericalVariance()
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
hypergeometricDistribution0.cumulativeProbability(570)

# Test 628
# --- translated method: test628 ---
hypergeometricDistribution0 = HypergeometricDistribution(940, 0, 0)
intArray0 = hypergeometricDistribution0.sample(940)
double0 = hypergeometricDistribution0.cumulativeProbability(0)
double1 = hypergeometricDistribution0.getNumericalVariance()
int0 = hypergeometricDistribution0.sample()
int1 = hypergeometricDistribution0.inverseCumulativeProbability(0.0)
int2 = hypergeometricDistribution0.getSupportUpperBound()
double2 = hypergeometricDistribution0.cumulativeProbability(940)
int3 = hypergeometricDistribution0.sample()
hypergeometricDistribution0.reseedRandomGenerator((JLong(-3703)))
int4 = hypergeometricDistribution0.getSupportUpperBound()
int5 = hypergeometricDistribution0.solveInverseCumulativeProbability((-270.863424), 562, 940)
double3 = hypergeometricDistribution0.getNumericalVariance()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (0) must be less than or equal to upper endpoint (-3,744)
hypergeometricDistribution0.cumulativeProbability(0, (-3744))
} catch(Throwable t) {
verifyOracleException(t)

# Test 385
# --- translated method: test385 ---
hypergeometricDistribution0 = HypergeometricDistribution(940, 0, 0)
intArray0 = hypergeometricDistribution0.sample(940)
double0 = hypergeometricDistribution0.cumulativeProbability(0)
double1 = hypergeometricDistribution0.getNumericalVariance()
int0 = hypergeometricDistribution0.sample()
int1 = hypergeometricDistribution0.inverseCumulativeProbability(0.0)
int2 = hypergeometricDistribution0.getSupportUpperBound()
double2 = hypergeometricDistribution0.cumulativeProbability(940)
int3 = hypergeometricDistribution0.sample()
hypergeometricDistribution0.reseedRandomGenerator((JLong(-3673)))
int4 = hypergeometricDistribution0.getSupportUpperBound()
int5 = hypergeometricDistribution0.solveInverseCumulativeProbability((-270.863424), 562, 940)
double3 = hypergeometricDistribution0.getNumericalVariance()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (0) must be less than or equal to upper endpoint (-3,744)
hypergeometricDistribution0.cumulativeProbability(0, (-3744))
} catch(Throwable t) {
verifyOracleException(t)

# Test 74
# --- translated method: test74 ---
hypergeometricDistribution0 = HypergeometricDistribution(372, 372, 372)
double0 = hypergeometricDistribution0.cumulativeProbability(372)
int0 = 0
int1 = hypergeometricDistribution0.getSupportLowerBound()
double1 = hypergeometricDistribution0.cumulativeProbability((-678))
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (372) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(372, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 48
# --- translated method: test48 ---
int0 = 1
hypergeometricDistribution0 = HypergeometricDistribution(1045, 1, 1045)
hypergeometricDistribution0.reseedRandomGenerator(1)
int1 = hypergeometricDistribution0.inverseCumulativeProbability(1)
int2 = hypergeometricDistribution0.getPopulationSize()
double0 = hypergeometricDistribution0.calculateNumericalVariance()
double1 = hypergeometricDistribution0.probability((-1399))
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,045) must be less than or equal to upper endpoint (1)
hypergeometricDistribution0.cumulativeProbability(1045, 1)
} catch(Throwable t) {
verifyOracleException(t)

# Test 42
# --- translated method: test42 ---
int0 = 1190
hypergeometricDistribution0 = HypergeometricDistribution(1190, 1190, 1190)
double0 = hypergeometricDistribution0.getNumericalVariance()
int1 = hypergeometricDistribution0.sample()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (0) must be less than or equal to upper endpoint (-2,899)
hypergeometricDistribution0.cumulativeProbability(0, (-2899))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1886
# --- translated method: test1886 ---
hypergeometricDistribution0 = HypergeometricDistribution(1794, 1794, 1399)
double0 = hypergeometricDistribution0.cumulativeProbability(1794)
hypergeometricDistribution0.reseedRandomGenerator(JLong(2063))
int0 = hypergeometricDistribution0.getSupportLowerBound()
intArray0 = hypergeometricDistribution0.sample(1794)
boolean0 = hypergeometricDistribution0.isSupportConnected()
boolean1 = hypergeometricDistribution0.isSupportConnected()
double1 = hypergeometricDistribution0.upperCumulativeProbability(11)
double2 = hypergeometricDistribution0.getNumericalVariance()
well19937a0 = Well19937a(intArray0)
hypergeometricDistribution1 = HypergeometricDistribution(well19937a0, 1794, 1399, 1399)
int1 = hypergeometricDistribution1.getSampleSize()
double3 = hypergeometricDistribution1.getNumericalVariance()
double4 = hypergeometricDistribution0.probability(36)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,794) must be less than or equal to upper endpoint (1,399)
hypergeometricDistribution1.cumulativeProbability(1794, 1399)
} catch(Throwable t) {
verifyOracleException(t)

# Test 16
# --- translated method: test16 ---
hypergeometricDistribution0 = HypergeometricDistribution(2464, 2464, 1138)
int0 = hypergeometricDistribution0.solveInverseCumulativeProbability(0.0, 2464, 319)
boolean0 = hypergeometricDistribution0.isSupportConnected()
int1 = hypergeometricDistribution0.sample()
intArray0 = hypergeometricDistribution0.sample(1293)
intArray1 = hypergeometricDistribution0.sample(131)
boolean1 = hypergeometricDistribution0.isSupportConnected()
boolean2 = hypergeometricDistribution0.isSupportConnected()
double0 = hypergeometricDistribution0.upperCumulativeProbability(1138)
double1 = hypergeometricDistribution0.getNumericalVariance()
int2 = hypergeometricDistribution0.getSampleSize()
double2 = hypergeometricDistribution0.getNumericalVariance()
double3 = hypergeometricDistribution0.probability(499)
double4 = hypergeometricDistribution0.getNumericalVariance()
double5 = hypergeometricDistribution0.probability(1138)
double6 = hypergeometricDistribution0.cumulativeProbability(1138)
int3 = hypergeometricDistribution0.sample()
double7 = hypergeometricDistribution0.probability(1138)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,138) must be less than or equal to upper endpoint (-548)
hypergeometricDistribution0.cumulativeProbability(1138, (-548))
} catch(Throwable t) {
verifyOracleException(t)

# Test 34
# --- translated method: test34_dup2 ---
hypergeometricDistribution0 = HypergeometricDistribution(181, 181, 181)
int0 = hypergeometricDistribution0.sample()
int1 = hypergeometricDistribution0.sample()
hypergeometricDistribution0.reseedRandomGenerator((JLong(-2429)))
double0 = hypergeometricDistribution0.getNumericalVariance()
int2 = hypergeometricDistribution0.sample()
double1 = hypergeometricDistribution0.probability(181)
int3 = hypergeometricDistribution0.getSupportUpperBound()
int4 = hypergeometricDistribution0.getSupportUpperBound()
int5 = hypergeometricDistribution0.sample()
double2 = hypergeometricDistribution0.upperCumulativeProbability(181)
int6 = hypergeometricDistribution0.getSampleSize()
int7 = hypergeometricDistribution0.getSupportLowerBound()
int8 = hypergeometricDistribution0.solveInverseCumulativeProbability(1792.44768646, (-249), (-498))
double3 = hypergeometricDistribution0.upperCumulativeProbability(181)
double4 = hypergeometricDistribution0.probability(181)
hypergeometricDistribution0.reseedRandomGenerator(JLong(0))
double5 = hypergeometricDistribution0.upperCumulativeProbability(2)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (423) must be less than or equal to upper endpoint (181)
hypergeometricDistribution0.cumulativeProbability(423, 181)
} catch(Throwable t) {
verifyOracleException(t)

# Test 60
# --- translated method: test60_dup1 ---
hypergeometricDistribution0 = HypergeometricDistribution(2437, 2437, 2437)
int0 = hypergeometricDistribution0.getSupportLowerBound()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (2,437) must be less than or equal to upper endpoint (-2,574)
hypergeometricDistribution0.cumulativeProbability(2437, (-2574))
} catch(Throwable t) {
verifyOracleException(t)

# Test 54
# --- translated method: test54 ---
int0 = 2144
hypergeometricDistribution0 = HypergeometricDistribution(2144, 0, 2144)
int1 = hypergeometricDistribution0.getSampleSize()
double0 = hypergeometricDistribution0.getNumericalVariance()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (2,802) must be less than or equal to upper endpoint (2,144)
hypergeometricDistribution0.cumulativeProbability(2802, 2144)
} catch(Throwable t) {
verifyOracleException(t)

# Test 40
# --- translated method: test40_dup1 ---
hypergeometricDistribution0 = HypergeometricDistribution(1227, 1227, 1227)
double0 = hypergeometricDistribution0.getNumericalVariance()
int0 = hypergeometricDistribution0.getSupportLowerBound()
double1 = hypergeometricDistribution0.getNumericalVariance()
int1 = hypergeometricDistribution0.inverseCumulativeProbability(1.5811884868243975E-11)
double2 = hypergeometricDistribution0.getNumericalVariance()
int2 = hypergeometricDistribution0.getSupportLowerBound()
intArray0 = hypergeometricDistribution0.sample(1227)
hypergeometricDistribution0.reseedRandomGenerator(1227)
int3 = hypergeometricDistribution0.sample()
int4 = hypergeometricDistribution0.getPopulationSize()
int5 = hypergeometricDistribution0.getSampleSize()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (699) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(699, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 38
# --- translated method: test38_dup2 ---
hypergeometricDistribution0 = HypergeometricDistribution(4378, 4378, 2)
int0 = hypergeometricDistribution0.sample()
hypergeometricDistribution0.reseedRandomGenerator(4378)
double0 = hypergeometricDistribution0.getNumericalVariance()
hypergeometricDistribution0.reseedRandomGenerator(4378)
int1 = hypergeometricDistribution0.getSupportLowerBound()
int2 = hypergeometricDistribution0.getPopulationSize()
int3 = hypergeometricDistribution0.getSampleSize()
double1 = hypergeometricDistribution0.probability(2)
int4 = hypergeometricDistribution0.getSupportLowerBound()
int5 = hypergeometricDistribution0.getNumberOfSuccesses()
int6 = hypergeometricDistribution0.getSampleSize()
double2 = hypergeometricDistribution0.calculateNumericalVariance()
hypergeometricDistribution0.reseedRandomGenerator(JLong(9193070505571053912))
double3 = hypergeometricDistribution0.upperCumulativeProbability(2)
double4 = hypergeometricDistribution0.cumulativeProbability(4378)
int7 = 1
double5 = hypergeometricDistribution0.upperCumulativeProbability(2)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(1, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 32
# --- translated method: test32_dup2 ---
well19937c0 = Well19937c()
int0 = 0
long0 = well19937c0.nextLong()
well19937c0.setSeed(0)
long1 = well19937c0.nextLong()
hypergeometricDistribution0 = HypergeometricDistribution(well19937c0, 1417, 1417, 1417)
double0 = hypergeometricDistribution0.probability(0)
long2 = well19937c0.nextLong(JLong(1885))
int1 = hypergeometricDistribution0.getSupportUpperBound()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,417) must be less than or equal to upper endpoint (2)
hypergeometricDistribution0.cumulativeProbability(1417, 2)
} catch(Throwable t) {
verifyOracleException(t)

# Test 20
# --- translated method: test20_dup2 ---
int0 = 0
hypergeometricDistribution0 = HypergeometricDistribution(437, 0, 0)
double0 = hypergeometricDistribution0.cumulativeProbability(0)
int1 = hypergeometricDistribution0.inverseCumulativeProbability(1.0)
hypergeometricDistribution0.reseedRandomGenerator(437)
int2 = hypergeometricDistribution0.getSampleSize()
int3 = hypergeometricDistribution0.getSupportLowerBound()
int4 = hypergeometricDistribution0.getSupportUpperBound()
double1 = hypergeometricDistribution0.cumulativeProbability(2052)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (437) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(437, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 4
# --- translated method: test4_dup1 ---
well44497b0 = Well44497b()
double0 = well44497b0.nextGaussian()
int0 = 2907
hypergeometricDistribution0 = HypergeometricDistribution(well44497b0, 2907, 2907, 1)
int1 = hypergeometricDistribution0.getSupportLowerBound()
double1 = hypergeometricDistribution0.upperCumulativeProbability((-1))
int2 = hypergeometricDistribution0.sample()
double2 = well44497b0.nextDouble()
boolean0 = hypergeometricDistribution0.isSupportConnected()
int3 = hypergeometricDistribution0.getSampleSize()
double3 = well44497b0.nextGaussian()
int4 = hypergeometricDistribution0.getPopulationSize()
int5 = hypergeometricDistribution0.getNumberOfSuccesses()
double4 = hypergeometricDistribution0.cumulativeProbability((-1))
int6 = hypergeometricDistribution0.getPopulationSize()
float0 = well44497b0.nextFloat()
double5 = hypergeometricDistribution0.upperCumulativeProbability((-30))
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1) must be less than or equal to upper endpoint (-30)
hypergeometricDistribution0.cumulativeProbability(1, (-30))
} catch(Throwable t) {
verifyOracleException(t)

# Test 116
# --- translated method: test116 ---
hypergeometricDistribution0 = HypergeometricDistribution(JObject(None, JClass("org.apache.commons.math3.random.RandomGenerator")), 2615, 2615, 2615)
double0 = hypergeometricDistribution0.cumulativeProbability(2615)
double1 = hypergeometricDistribution0.getNumericalVariance()
int0 = hypergeometricDistribution0.getSupportUpperBound()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,246) must be less than or equal to upper endpoint (-1,371)
hypergeometricDistribution0.cumulativeProbability(1246, (-1371))
} catch(Throwable t) {
verifyOracleException(t)

# Test 82
# --- translated method: test82 ---
int0 = 1302
hypergeometricDistribution0 = HypergeometricDistribution(1302, 1, 1)
double0 = hypergeometricDistribution0.getNumericalVariance()
hypergeometricDistribution0.reseedRandomGenerator(1)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1) must be less than or equal to upper endpoint (-1)
hypergeometricDistribution0.cumulativeProbability(1, (-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 74
# --- translated method: test74_dup1 ---
int0 = 1345
hypergeometricDistribution0 = HypergeometricDistribution(1345, 1345, 1345)
double0 = hypergeometricDistribution0.getNumericalVariance()
int1 = hypergeometricDistribution0.inverseCumulativeProbability(0.0)
double1 = hypergeometricDistribution0.probability(0)
double2 = hypergeometricDistribution0.getNumericalVariance()
intArray0 = hypergeometricDistribution0.sample(1345)
double3 = hypergeometricDistribution0.probability(1345)
intArray1 = hypergeometricDistribution0.sample(588)
int2 = hypergeometricDistribution0.getSupportLowerBound()
int3 = hypergeometricDistribution0.getSupportUpperBound()
int4 = 1836
double4 = hypergeometricDistribution0.getNumericalVariance()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,836) must be less than or equal to upper endpoint (1,345)
hypergeometricDistribution0.cumulativeProbability(1836, 1345)
} catch(Throwable t) {
verifyOracleException(t)

# Test 833
# --- translated method: test833 ---
int0 = 1345
hypergeometricDistribution0 = HypergeometricDistribution(1345, 1345, 1345)
double0 = hypergeometricDistribution0.probability(0)
intArray0 = hypergeometricDistribution0.sample(1345)
int1 = 588
intArray1 = hypergeometricDistribution0.sample(588)
int2 = hypergeometricDistribution0.getSupportLowerBound()
int3 = hypergeometricDistribution0.getSupportUpperBound()
double1 = hypergeometricDistribution0.getNumericalVariance()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,836) must be less than or equal to upper endpoint (1,345)
hypergeometricDistribution0.cumulativeProbability(1836, 1345)
} catch(Throwable t) {
verifyOracleException(t)

# Test 938
# --- translated method: test938 ---
int0 = 1345
hypergeometricDistribution0 = HypergeometricDistribution(1345, 1345, 1345)
double0 = hypergeometricDistribution0.probability(0)
intArray0 = hypergeometricDistribution0.sample(1345)
intArray1 = hypergeometricDistribution0.sample(588)
int1 = hypergeometricDistribution0.getSupportLowerBound()
int2 = hypergeometricDistribution0.getSupportUpperBound()
double1 = hypergeometricDistribution0.getNumericalVariance()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,836) must be less than or equal to upper endpoint (1,345)
hypergeometricDistribution0.cumulativeProbability(1836, 1345)
} catch(Throwable t) {
verifyOracleException(t)

# Test 959
# --- translated method: test959 ---
hypergeometricDistribution0 = HypergeometricDistribution(349, 72, 349)
double0 = hypergeometricDistribution0.upperCumulativeProbability((-2797))
int0 = hypergeometricDistribution0.getSupportUpperBound()
double1 = hypergeometricDistribution0.getNumericalVariance()
int1 = hypergeometricDistribution0.solveInverseCumulativeProbability(349, 0, 0)
int2 = hypergeometricDistribution0.getSupportLowerBound()
int3 = hypergeometricDistribution0.getSupportLowerBound()
double2 = hypergeometricDistribution0.probability(0)
hypergeometricDistribution0.reseedRandomGenerator(0)
intArray0 = hypergeometricDistribution0.sample(72)
boolean0 = hypergeometricDistribution0.isSupportConnected()
double3 = hypergeometricDistribution0.getNumericalVariance()
intArray1 = hypergeometricDistribution0.sample(2)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (342) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(342, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1198
# --- translated method: test1198 ---
int0 = 1350
hypergeometricDistribution0 = HypergeometricDistribution(1350, 1350, 0)
int1 = hypergeometricDistribution0.sample()
double0 = hypergeometricDistribution0.getNumericalVariance()
double1 = hypergeometricDistribution0.probability((-1798))
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,350) must be less than or equal to upper endpoint (1,131)
hypergeometricDistribution0.cumulativeProbability(1350, 1131)
} catch(Throwable t) {
verifyOracleException(t)

# Test 8
# --- translated method: test8 ---
int0 = 1020
hypergeometricDistribution0 = HypergeometricDistribution(1020, 1020, 1020)
hypergeometricDistribution0.reseedRandomGenerator(JLong(2047))
int1 = hypergeometricDistribution0.getNumberOfSuccesses()
hypergeometricDistribution0.reseedRandomGenerator(1020)
int2 = 1047
double0 = hypergeometricDistribution0.probability(1047)
int3 = hypergeometricDistribution0.getSupportUpperBound()
int4 = hypergeometricDistribution0.getPopulationSize()
int5 = hypergeometricDistribution0.getSupportLowerBound()
int6 = hypergeometricDistribution0.getSupportUpperBound()
int7 = hypergeometricDistribution0.getPopulationSize()
int8 = 2
int9 = hypergeometricDistribution0.solveInverseCumulativeProbability(0.0, 1047, 2)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(1, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 796
# --- translated method: test796 ---
int0 = 967
hypergeometricDistribution0 = HypergeometricDistribution(967, 967, 107)
int1 = hypergeometricDistribution0.solveInverseCumulativeProbability(0.0, 2482, 967)
int2 = hypergeometricDistribution0.sample()
int3 = hypergeometricDistribution0.sample()
hypergeometricDistribution0.reseedRandomGenerator(107)
double0 = hypergeometricDistribution0.getNumericalMean()
int4 = hypergeometricDistribution0.getSupportLowerBound()
double1 = hypergeometricDistribution0.getNumericalVariance()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (107) must be less than or equal to upper endpoint (-214)
hypergeometricDistribution0.cumulativeProbability(107, (-214))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1568
# --- translated method: test1568 ---
well44497a0 = Well44497a()
double0 = well44497a0.nextGaussian()
int0 = 591
hypergeometricDistribution0 = HypergeometricDistribution(well44497a0, 591, 591, 591)
hypergeometricDistribution1 = HypergeometricDistribution(591, 57, 57)
double1 = hypergeometricDistribution1.getNumericalVariance()
byte0 = JByte(0)
int1 = hypergeometricDistribution1.getNumberOfSuccesses()
double2 = hypergeometricDistribution0.getNumericalVariance()
double3 = hypergeometricDistribution1.probability(591)
int2 = 1328
int3 = hypergeometricDistribution0.inverseCumulativeProbability(0.0)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (454) must be less than or equal to upper endpoint (57)
hypergeometricDistribution0.cumulativeProbability(454, 57)
} catch(Throwable t) {
verifyOracleException(t)

# Test 42
# --- translated method: test42_dup1 ---
hypergeometricDistribution0 = HypergeometricDistribution(1836, 1836, 807)
int0 = hypergeometricDistribution0.sample()
double0 = hypergeometricDistribution0.cumulativeProbability(807, 807)
int1 = hypergeometricDistribution0.getSampleSize()
int2 = hypergeometricDistribution0.getSupportUpperBound()
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,836) must be less than or equal to upper endpoint (0)
hypergeometricDistribution0.cumulativeProbability(1836, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 30
# --- translated method: test30_dup2 ---
int0 = 2
hypergeometricDistribution0 = HypergeometricDistribution(2, 2, 0)
int1 = hypergeometricDistribution0.sample()
int2 = 815
int3 = 2175
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,883) must be less than or equal to upper endpoint (1,041)
hypergeometricDistribution0.cumulativeProbability(1883, 1041)
} catch(Throwable t) {
verifyOracleException(t)

# Test 966
# --- translated method: test966 ---
well1024a0 = Well1024a()
int0 = 1056
hypergeometricDistribution0 = HypergeometricDistribution(well1024a0, 572, 572, 572)
double0 = hypergeometricDistribution0.getNumericalVariance()
double1 = hypergeometricDistribution0.calculateNumericalVariance()
int1 = hypergeometricDistribution0.getPopulationSize()
intArray0 = hypergeometricDistribution0.sample(1056)
# Declared exception: org.apache.commons.math3.exception.NumberIsTooLargeException
# lower endpoint (1,056) must be less than or equal to upper endpoint (572)
hypergeometricDistribution0.cumulativeProbability(1056, 572)
} catch(Throwable t) {
verifyOracleException(t)
