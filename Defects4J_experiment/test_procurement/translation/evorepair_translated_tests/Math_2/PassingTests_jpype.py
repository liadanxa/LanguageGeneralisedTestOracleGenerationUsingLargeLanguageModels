# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Math_2\PassingTests.java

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

# Test 2713
# --- translated method: test2713 ---
well512a0 = Well512a(2456)
long0 = well512a0.nextLong(JLong(2456))
int0 = 678
boolean0 = well512a0.nextBoolean()
boolean1 = well512a0.nextBoolean()
hypergeometricDistribution0 = HypergeometricDistribution(well512a0, 1292, 244, 678)
double0 = well512a0.nextDouble()
double1 = well512a0.nextGaussian()
int1 = hypergeometricDistribution0.getSupportUpperBound()
float0 = well512a0.nextFloat()
int2 = hypergeometricDistribution0.getSupportUpperBound()
int3 = hypergeometricDistribution0.sample()
int4 = hypergeometricDistribution0.getNumberOfSuccesses()
double2 = hypergeometricDistribution0.getNumericalVariance()
int5 = (-1)
double3 = hypergeometricDistribution0.cumulativeProbability((-1))

# Test 2638
# --- translated method: test2638 ---
int0 = 10
int1 = 122
hypergeometricDistribution0 = HypergeometricDistribution(659, 204, 122)
double0 = hypergeometricDistribution0.upperCumulativeProbability(122)
double1 = hypergeometricDistribution0.getNumericalVariance()
int2 = hypergeometricDistribution0.getSupportLowerBound()
int3 = hypergeometricDistribution0.sample()
double2 = hypergeometricDistribution0.cumulativeProbability(204)

# Test 2392
# --- translated method: test2392 ---
well512a0 = Well512a(2456)
long0 = well512a0.nextLong(JLong(2456))
boolean0 = well512a0.nextBoolean()
boolean1 = well512a0.nextBoolean()
hypergeometricDistribution0 = HypergeometricDistribution(well512a0, 1292, 244, 678)
double0 = well512a0.nextDouble()
double1 = well512a0.nextGaussian()
int0 = hypergeometricDistribution0.getSupportUpperBound()
float0 = well512a0.nextFloat()
int1 = hypergeometricDistribution0.getSupportUpperBound()
double2 = hypergeometricDistribution0.probability(222)
double3 = hypergeometricDistribution0.probability(1292)
int2 = hypergeometricDistribution0.getSupportLowerBound()
well512a0.setSeed(2456)
double4 = hypergeometricDistribution0.cumulativeProbability((-1274))

# Test 1816
# --- translated method: test1816 ---
well512a0 = Well512a(2456)
long0 = well512a0.nextLong(JLong(2456))
boolean0 = well512a0.nextBoolean()
boolean1 = well512a0.nextBoolean()
hypergeometricDistribution0 = HypergeometricDistribution(well512a0, 1292, 244, 678)
double0 = well512a0.nextDouble()
double1 = well512a0.nextGaussian()
int0 = hypergeometricDistribution0.getSupportUpperBound()
float0 = well512a0.nextFloat()
int1 = hypergeometricDistribution0.getSupportUpperBound()
double2 = hypergeometricDistribution0.probability(222)
double3 = hypergeometricDistribution0.probability(1292)
int2 = hypergeometricDistribution0.getSupportLowerBound()
int3 = hypergeometricDistribution0.getSupportLowerBound()
well512a0.setSeed(2456)
double4 = hypergeometricDistribution0.cumulativeProbability((-1274))

# Test 2081
# --- translated method: test2081 ---
well512a0 = Well512a(2468)
long0 = well512a0.nextLong(JLong(2468))
boolean0 = well512a0.nextBoolean()
boolean1 = well512a0.nextBoolean()
hypergeometricDistribution0 = HypergeometricDistribution(well512a0, 1292, 244, 678)
double0 = well512a0.nextDouble()
double1 = well512a0.nextGaussian()
int0 = hypergeometricDistribution0.getSupportUpperBound()
float0 = well512a0.nextFloat()
int1 = hypergeometricDistribution0.getSupportUpperBound()
double2 = hypergeometricDistribution0.probability(222)
double3 = hypergeometricDistribution0.probability(1292)
int2 = hypergeometricDistribution0.getSupportLowerBound()
int3 = hypergeometricDistribution0.getSupportLowerBound()
well512a0.setSeed(2468)
double4 = hypergeometricDistribution0.cumulativeProbability((-1274))

# Test 2334
# --- translated method: test2334 ---
well512a0 = Well512a(2468)
long0 = well512a0.nextLong(JLong(2468))
boolean0 = well512a0.nextBoolean()
boolean1 = well512a0.nextBoolean()
hypergeometricDistribution0 = HypergeometricDistribution(well512a0, 1292, 244, 678)
double0 = well512a0.nextDouble()
double1 = well512a0.nextGaussian()
int0 = hypergeometricDistribution0.getSupportUpperBound()
float0 = well512a0.nextFloat()
int1 = hypergeometricDistribution0.getSupportUpperBound()
double2 = hypergeometricDistribution0.probability(222)
double3 = hypergeometricDistribution0.probability(1292)
int2 = hypergeometricDistribution0.getSupportLowerBound()
int3 = hypergeometricDistribution0.getSupportLowerBound()
well512a0.setSeed(2468)
double4 = hypergeometricDistribution0.cumulativeProbability((-1274))

# Test 2663
# --- translated method: test2663 ---
well512a0 = Well512a(2468)
long0 = well512a0.nextLong(JLong(2468))
boolean0 = well512a0.nextBoolean()
boolean1 = well512a0.nextBoolean()
hypergeometricDistribution0 = HypergeometricDistribution(well512a0, 1292, 244, 678)
double0 = well512a0.nextDouble()
double1 = well512a0.nextGaussian()
int0 = hypergeometricDistribution0.getSupportUpperBound()
float0 = well512a0.nextFloat()
int1 = hypergeometricDistribution0.getSupportUpperBound()
double2 = hypergeometricDistribution0.probability(222)
double3 = hypergeometricDistribution0.probability(1292)
int2 = hypergeometricDistribution0.getSupportLowerBound()
int3 = hypergeometricDistribution0.getSupportLowerBound()
well512a0.setSeed(2468)
double4 = hypergeometricDistribution0.cumulativeProbability((-1274))

# Test 2108
# --- translated method: test2108 ---
hypergeometricDistribution0 = HypergeometricDistribution(2249, 99, 99)
double0 = hypergeometricDistribution0.cumulativeProbability(384, 2237)

# Test 3072
# --- translated method: test3072 ---
int0 = 188
mersenneTwister0 = MersenneTwister(188)
hypergeometricDistribution0 = HypergeometricDistribution(mersenneTwister0, 188, 188, 188)
int1 = hypergeometricDistribution0.getNumberOfSuccesses()
int2 = hypergeometricDistribution0.getSupportLowerBound()
intArray0 = hypergeometricDistribution0.sample(1265)
double0 = hypergeometricDistribution0.cumulativeProbability(188)

# Test 5262
# --- translated method: test5262 ---
well44497a0 = Well44497a()
well44497a0.setSeed(JLong(1398))
byteArray0 = JArrayJObject((3), JClass("JByte"))
byteArray0[0] = JByte(77)
double0 = well44497a0.nextDouble()
byteArray0[1] = JByte((-9))
well44497a0.nextBytes(byteArray0)
well44497a0.clear()
double1 = well44497a0.nextDouble()
well44497a0.setSeed((JLong(-514)))
well44497a0.setSeed(8)
byteArray0[2] = JByte(86)
well44497a0.clear()
int0 = well44497a0.nextInt(2)
well44497a0.nextBytes(byteArray0)
well44497a0.clear()
hypergeometricDistribution0 = HypergeometricDistribution(well44497a0, 1398, 107, 285)
int1 = hypergeometricDistribution0.getSupportUpperBound()
int2 = hypergeometricDistribution0.sample()
double2 = hypergeometricDistribution0.cumulativeProbability(505)

# Test 4332
# --- translated method: test4332 ---
well44497a0 = Well44497a()
well44497a0.setSeed(JLong(1398))
byteArray0 = JArrayJObject((3), JClass("JByte"))
byteArray0[0] = JByte(77)
double0 = well44497a0.nextDouble()
byteArray0[1] = JByte((-9))
well44497a0.nextBytes(byteArray0)
well44497a0.clear()
double1 = well44497a0.nextDouble()
well44497a0.setSeed((JLong(-514)))
well44497a0.setSeed(8)
byteArray0[2] = JByte(86)
well44497a0.clear()
int0 = well44497a0.nextInt(2)
well44497a0.nextBytes(byteArray0)
well44497a0.clear()
hypergeometricDistribution0 = HypergeometricDistribution(well44497a0, 1398, 107, 285)
double2 = hypergeometricDistribution0.cumulativeProbability(107)

# Test 6578
# --- translated method: test6578 ---
int0 = 2816
hypergeometricDistribution0 = HypergeometricDistribution(2816, 190, 1472)
double0 = hypergeometricDistribution0.upperCumulativeProbability(2816)
double1 = hypergeometricDistribution0.cumulativeProbability((-1))

# Test 6250
# --- translated method: test6250 ---
hypergeometricDistribution0 = HypergeometricDistribution(2816, 190, 1472)
double0 = hypergeometricDistribution0.upperCumulativeProbability(2816)
double1 = hypergeometricDistribution0.cumulativeProbability((-1))

# Test 5469
# --- translated method: test5469 ---
hypergeometricDistribution0 = HypergeometricDistribution(2816, 190, 1472)
double0 = hypergeometricDistribution0.upperCumulativeProbability(2816)
double1 = hypergeometricDistribution0.cumulativeProbability((-1))

# Test 2176
# --- translated method: test2176 ---
well1024a0 = Well1024a(2)
well1024a0.setSeed(JLong(2))
hypergeometricDistribution0 = HypergeometricDistribution(1328, 16, 16)
double0 = hypergeometricDistribution0.cumulativeProbability(2)

# Test 94
# --- translated method: test94 ---
mersenneTwister0 = MersenneTwister((JLong(-971)))
intArray0 = JArrayJObject((1), JClass("JInt"))
intArray0[0] = 2
mersenneTwister0.setSeed(intArray0)
hypergeometricDistribution0 = HypergeometricDistribution(mersenneTwister0, 2, 2, 2)
int0 = hypergeometricDistribution0.getSampleSize()
boolean0 = mersenneTwister0.nextBoolean()
int1 = hypergeometricDistribution0.getNumberOfSuccesses()
int2 = mersenneTwister0.nextInt()
int3 = hypergeometricDistribution0.getPopulationSize()
double0 = hypergeometricDistribution0.getNumericalVariance()
int4 = hypergeometricDistribution0.getNumberOfSuccesses()
mersenneTwister0.clear()
double1 = hypergeometricDistribution0.probability(0)
double2 = hypergeometricDistribution0.getNumericalVariance()
double3 = hypergeometricDistribution0.cumulativeProbability(2)

# Test 3200
# --- translated method: test3200 ---
well44497a0 = Well44497a((JLong(-1)))
int0 = 667
hypergeometricDistribution0 = HypergeometricDistribution(883, 667, 224)
int1 = hypergeometricDistribution0.sample()
int2 = 2
double0 = hypergeometricDistribution0.cumulativeProbability((-5686), 2)

# Test 3150
# --- translated method: test3150 ---
mersenneTwister0 = MersenneTwister(22)
mersenneTwister0.setSeed(JLong(22))
hypergeometricDistribution0 = HypergeometricDistribution(mersenneTwister0, 1295, 308, 308)
int0 = hypergeometricDistribution0.sample()
mersenneTwister0.setSeed((-7))
int1 = hypergeometricDistribution0.getPopulationSize()
double0 = hypergeometricDistribution0.cumulativeProbability(22, 903)

# Test 3046
# --- translated method: test3046 ---
well44497a0 = Well44497a((JLong(-1)))
int0 = 871
int1 = 208
hypergeometricDistribution0 = HypergeometricDistribution(871, 667, 208)
double0 = hypergeometricDistribution0.cumulativeProbability(871)

# Test 2809
# --- translated method: test2809 ---
well44497a0 = Well44497a((JLong(-1)))
int0 = 208
int1 = 667
hypergeometricDistribution0 = HypergeometricDistribution(883, 667, 208)
int2 = hypergeometricDistribution0.sample()
double0 = hypergeometricDistribution0.cumulativeProbability((-5686), 2)
double1 = hypergeometricDistribution0.cumulativeProbability(667)

# Test 2701
# --- translated method: test2701 ---
int0 = 883
int1 = 667
hypergeometricDistribution0 = HypergeometricDistribution(883, 667, 208)
int2 = hypergeometricDistribution0.inverseCumulativeProbability(1.178204606523101E-7)
double0 = hypergeometricDistribution0.cumulativeProbability(2703)

# Test 2781
# --- translated method: test2781 ---
well44497a0 = Well44497a((JLong(-1)))
hypergeometricDistribution0 = HypergeometricDistribution(883, 683, 208)
double0 = hypergeometricDistribution0.cumulativeProbability((-5686), 2)
double1 = hypergeometricDistribution0.cumulativeProbability(683)
int0 = hypergeometricDistribution0.getSampleSize()
int1 = hypergeometricDistribution0.sample()
hypergeometricDistribution1 = HypergeometricDistribution(well44497a0, 683, 161, 161)
double2 = hypergeometricDistribution0.cumulativeProbability((-2279), 1000)

# Test 34
# --- translated method: test34 ---
hypergeometricDistribution0 = HypergeometricDistribution(3242, 3242, 0)
double0 = hypergeometricDistribution0.cumulativeProbability((-3127), 1644)
double1 = hypergeometricDistribution0.cumulativeProbability(3242)

# Test 28
# --- translated method: test28 ---
int0 = 685
int1 = 0
hypergeometricDistribution0 = HypergeometricDistribution(685, 0, 0)
int2 = hypergeometricDistribution0.getSupportLowerBound()
double0 = hypergeometricDistribution0.cumulativeProbability(685)

# Test 2683
# --- translated method: test2683 ---
hypergeometricDistribution0 = HypergeometricDistribution(2320, 2320, 517)
double0 = hypergeometricDistribution0.upperCumulativeProbability(517)
int0 = hypergeometricDistribution0.inverseCumulativeProbability(1.0)
well44497a0 = Well44497a(JLong(0))
hypergeometricDistribution1 = HypergeometricDistribution(well44497a0, 517, 517, 517)
double1 = hypergeometricDistribution1.getNumericalMean()
double2 = hypergeometricDistribution1.cumulativeProbability(517, 2200)

# Test 2483
# --- translated method: test2483 ---
hypergeometricDistribution0 = HypergeometricDistribution(2320, 2320, 524)
double0 = hypergeometricDistribution0.upperCumulativeProbability(524)
int0 = hypergeometricDistribution0.inverseCumulativeProbability(1.0)
well44497a0 = Well44497a(JLong(0))
hypergeometricDistribution1 = HypergeometricDistribution(well44497a0, 524, 524, 524)
double1 = hypergeometricDistribution1.getNumericalMean()
double2 = hypergeometricDistribution1.cumulativeProbability(524, 2200)

# Test 20
# --- translated method: test20 ---
int0 = 1116
hypergeometricDistribution0 = HypergeometricDistribution(1116, 1116, 1116)
double0 = hypergeometricDistribution0.cumulativeProbability(0)

# Test 1937
# --- translated method: test1937 ---
int0 = 0
hypergeometricDistribution0 = HypergeometricDistribution(JObject(None, JClass("org.apache.commons.math3.random.RandomGenerator")), 3666, 0, 0)
double0 = hypergeometricDistribution0.cumulativeProbability(0)

# Test 1759
# --- translated method: test1759 ---
hypergeometricDistribution0 = HypergeometricDistribution(JObject(None, JClass("org.apache.commons.math3.random.RandomGenerator")), 3624, 0, 0)
double0 = hypergeometricDistribution0.cumulativeProbability(0)

# Test 2809
# --- translated method: test2809_dup1 ---
int0 = 0
hypergeometricDistribution0 = HypergeometricDistribution(JObject(None, JClass("org.apache.commons.math3.random.RandomGenerator")), 3666, 0, 0)
double0 = hypergeometricDistribution0.cumulativeProbability(0)

# Test 2351
# --- translated method: test2351 ---
well44497a0 = Well44497a(JLong(2))
hypergeometricDistribution0 = HypergeometricDistribution(well44497a0, 1549, 1549, 2)
int0 = hypergeometricDistribution0.sample()
double0 = hypergeometricDistribution0.upperCumulativeProbability(0)
double1 = hypergeometricDistribution0.getNumericalVariance()
int1 = hypergeometricDistribution0.getSupportLowerBound()
int2 = hypergeometricDistribution0.getSupportLowerBound()
int3 = hypergeometricDistribution0.inverseCumulativeProbability(0)
double2 = hypergeometricDistribution0.probability(1221)
int4 = hypergeometricDistribution0.getNumberOfSuccesses()
well44497a0.clear()
double3 = hypergeometricDistribution0.upperCumulativeProbability(2)
double4 = hypergeometricDistribution0.calculateNumericalVariance()
int5 = hypergeometricDistribution0.getSupportLowerBound()
int6 = hypergeometricDistribution0.sample()
int7 = hypergeometricDistribution0.getNumberOfSuccesses()
int8 = hypergeometricDistribution0.solveInverseCumulativeProbability(0.0, (-1620), 1549)
well44497a0.clear()
hypergeometricDistribution1 = HypergeometricDistribution(380, 2, 2)
double5 = hypergeometricDistribution1.getNumericalMean()
int9 = hypergeometricDistribution0.getSupportLowerBound()
double6 = hypergeometricDistribution0.cumulativeProbability(863)
int10 = hypergeometricDistribution1.getNumberOfSuccesses()
double7 = hypergeometricDistribution0.cumulativeProbability(2)

# Test 2283
# --- translated method: test2283 ---
hypergeometricDistribution0 = HypergeometricDistribution(JObject(None, JClass("org.apache.commons.math3.random.RandomGenerator")), 3624, 0, 0)
double0 = hypergeometricDistribution0.cumulativeProbability(0)

# Test 2111
# --- translated method: test2111 ---
hypergeometricDistribution0 = HypergeometricDistribution(JObject(None, JClass("org.apache.commons.math3.random.RandomGenerator")), 3624, 0, 0)
double0 = hypergeometricDistribution0.cumulativeProbability(0)

# Test 1370
# --- translated method: test1370 ---
well44497a0 = Well44497a(JLong(2))
hypergeometricDistribution0 = HypergeometricDistribution(well44497a0, 1549, 1549, 2)
int0 = hypergeometricDistribution0.sample()
double0 = hypergeometricDistribution0.upperCumulativeProbability(0)
double1 = hypergeometricDistribution0.getNumericalVariance()
int1 = hypergeometricDistribution0.getSupportLowerBound()
int2 = hypergeometricDistribution0.getSupportLowerBound()
int3 = hypergeometricDistribution0.inverseCumulativeProbability(0)
double2 = hypergeometricDistribution0.probability(1221)
int4 = hypergeometricDistribution0.getNumberOfSuccesses()
well44497a0.clear()
double3 = hypergeometricDistribution0.upperCumulativeProbability(2)
double4 = hypergeometricDistribution0.calculateNumericalVariance()
int5 = hypergeometricDistribution0.getSupportLowerBound()
int6 = hypergeometricDistribution0.sample()
int7 = hypergeometricDistribution0.getNumberOfSuccesses()
well44497a0.clear()
hypergeometricDistribution1 = HypergeometricDistribution(380, 2, 2)
double5 = hypergeometricDistribution1.getNumericalMean()
int8 = hypergeometricDistribution0.getSupportLowerBound()
double6 = hypergeometricDistribution0.cumulativeProbability(863)
int9 = hypergeometricDistribution1.getNumberOfSuccesses()
double7 = hypergeometricDistribution0.cumulativeProbability(2)

# Test 12
# --- translated method: test12 ---
hypergeometricDistribution0 = HypergeometricDistribution(JObject(None, JClass("org.apache.commons.math3.random.RandomGenerator")), 3666, 0, 0)
double0 = hypergeometricDistribution0.cumulativeProbability(0)

# Test 3776
# --- translated method: test3776 ---
hypergeometricDistribution0 = HypergeometricDistribution(1779, 895, 895)
hypergeometricDistribution0.reseedRandomGenerator(1779)
int0 = 0
double0 = hypergeometricDistribution0.upperCumulativeProbability(0)
double1 = hypergeometricDistribution0.cumulativeProbability((-1))

# Test 3607
# --- translated method: test3607 ---
int0 = 1779
hypergeometricDistribution0 = HypergeometricDistribution(1779, 919, 919)
hypergeometricDistribution0.reseedRandomGenerator(1779)
double0 = hypergeometricDistribution0.upperCumulativeProbability(275)
double1 = hypergeometricDistribution0.cumulativeProbability((-1))

# Test 3413
# --- translated method: test3413 ---
int0 = 895
hypergeometricDistribution0 = HypergeometricDistribution(1779, 895, 895)
hypergeometricDistribution0.reseedRandomGenerator(1779)
int1 = (-1)
double0 = hypergeometricDistribution0.upperCumulativeProbability(0)
double1 = hypergeometricDistribution0.cumulativeProbability((-1))

# Test 778
# --- translated method: test778 ---
int0 = 1779
hypergeometricDistribution0 = HypergeometricDistribution(1779, 895, 895)
hypergeometricDistribution0.reseedRandomGenerator(1779)
int1 = 0
double0 = hypergeometricDistribution0.upperCumulativeProbability(0)
double1 = hypergeometricDistribution0.cumulativeProbability((-1))

# Test 4085
# --- translated method: test4085 ---
hypergeometricDistribution0 = HypergeometricDistribution(1779, 895, 895)
hypergeometricDistribution0.reseedRandomGenerator(1779)
int0 = (-1)
int1 = 0
double0 = hypergeometricDistribution0.upperCumulativeProbability(0)
double1 = hypergeometricDistribution0.cumulativeProbability((-1))

# Test 3853
# --- translated method: test3853 ---
hypergeometricDistribution0 = HypergeometricDistribution(1779, 895, 895)
hypergeometricDistribution0.reseedRandomGenerator(1779)
double0 = hypergeometricDistribution0.upperCumulativeProbability(0)
double1 = hypergeometricDistribution0.cumulativeProbability((-1))

# Test 3736
# --- translated method: test3736 ---
int0 = 1779
int1 = 895
hypergeometricDistribution0 = HypergeometricDistribution(1779, 895, 895)
hypergeometricDistribution0.reseedRandomGenerator(1779)
double0 = hypergeometricDistribution0.upperCumulativeProbability(0)
double1 = hypergeometricDistribution0.getNumericalVariance()
int2 = hypergeometricDistribution0.inverseCumulativeProbability(1.0)
int3 = hypergeometricDistribution0.getSupportUpperBound()
int4 = hypergeometricDistribution0.getNumberOfSuccesses()
int5 = hypergeometricDistribution0.getPopulationSize()
double2 = hypergeometricDistribution0.upperCumulativeProbability(895)
hypergeometricDistribution0.reseedRandomGenerator(1779)
double3 = hypergeometricDistribution0.upperCumulativeProbability(0)
int6 = 916
double4 = hypergeometricDistribution0.cumulativeProbability(916)

# Test 3536
# --- translated method: test3536 ---
hypergeometricDistribution0 = HypergeometricDistribution(1779, 895, 895)
hypergeometricDistribution0.reseedRandomGenerator(1779)
double0 = hypergeometricDistribution0.cumulativeProbability((-1), (-1))
double1 = hypergeometricDistribution0.cumulativeProbability((-1))

# Test 3335
# --- translated method: test3335 ---
hypergeometricDistribution0 = HypergeometricDistribution(1779, 895, 895)
hypergeometricDistribution0.reseedRandomGenerator(1779)
double0 = hypergeometricDistribution0.upperCumulativeProbability(0)
double1 = hypergeometricDistribution0.cumulativeProbability((-1))

# Test 3140
# --- translated method: test3140 ---
hypergeometricDistribution0 = HypergeometricDistribution(1779, 895, 895)
hypergeometricDistribution0.reseedRandomGenerator(1779)
double0 = hypergeometricDistribution0.upperCumulativeProbability(0)
double1 = hypergeometricDistribution0.cumulativeProbability((-1))

# Test 3112
# --- translated method: test3112 ---
hypergeometricDistribution0 = HypergeometricDistribution(1779, 895, 895)
hypergeometricDistribution0.reseedRandomGenerator(1779)
double0 = hypergeometricDistribution0.upperCumulativeProbability(0)
double1 = hypergeometricDistribution0.cumulativeProbability((-1))
double2 = hypergeometricDistribution0.getNumericalVariance()
int0 = hypergeometricDistribution0.inverseCumulativeProbability(1.0)
int1 = hypergeometricDistribution0.getSupportUpperBound()
hypergeometricDistribution0.reseedRandomGenerator(JLong(0))
int2 = hypergeometricDistribution0.getNumberOfSuccesses()
int3 = hypergeometricDistribution0.getPopulationSize()
double3 = hypergeometricDistribution0.upperCumulativeProbability(1779)
hypergeometricDistribution0.reseedRandomGenerator(JLong(0))
double4 = hypergeometricDistribution0.upperCumulativeProbability(1779)
double5 = hypergeometricDistribution0.cumulativeProbability((-3803))

# Test 3088
# --- translated method: test3088 ---
hypergeometricDistribution0 = HypergeometricDistribution(1779, 895, 895)
hypergeometricDistribution0.reseedRandomGenerator(1779)
double0 = hypergeometricDistribution0.upperCumulativeProbability(0)
double1 = hypergeometricDistribution0.getNumericalVariance()
int0 = hypergeometricDistribution0.inverseCumulativeProbability(1.0)
int1 = hypergeometricDistribution0.getSupportUpperBound()
int2 = hypergeometricDistribution0.getNumberOfSuccesses()
int3 = hypergeometricDistribution0.getPopulationSize()
double2 = hypergeometricDistribution0.upperCumulativeProbability(895)
hypergeometricDistribution0.reseedRandomGenerator(1779)
double3 = hypergeometricDistribution0.upperCumulativeProbability(0)
int4 = 916
double4 = hypergeometricDistribution0.cumulativeProbability(916)

# Test 3033
# --- translated method: test3033 ---
hypergeometricDistribution0 = HypergeometricDistribution(1779, 895, 895)
hypergeometricDistribution0.reseedRandomGenerator(1779)
double0 = hypergeometricDistribution0.upperCumulativeProbability(2)
double1 = hypergeometricDistribution0.cumulativeProbability((-1))

# Test 2940
# --- translated method: test2940 ---
hypergeometricDistribution0 = HypergeometricDistribution(1779, 895, 895)
hypergeometricDistribution0.reseedRandomGenerator(1779)
double0 = hypergeometricDistribution0.upperCumulativeProbability(0)
double1 = hypergeometricDistribution0.cumulativeProbability((-1))

# Test 2765
# --- translated method: test2765 ---
hypergeometricDistribution0 = HypergeometricDistribution(1779, 895, 895)
hypergeometricDistribution0.reseedRandomGenerator(1779)
double0 = hypergeometricDistribution0.upperCumulativeProbability(0)
double1 = hypergeometricDistribution0.cumulativeProbability((-1))
double2 = hypergeometricDistribution0.getNumericalVariance()
int0 = hypergeometricDistribution0.getSupportUpperBound()
hypergeometricDistribution0.reseedRandomGenerator(JLong(0))
int1 = hypergeometricDistribution0.getNumberOfSuccesses()
int2 = hypergeometricDistribution0.getPopulationSize()
hypergeometricDistribution0.reseedRandomGenerator(1779)
double3 = hypergeometricDistribution0.upperCumulativeProbability(0)
double4 = hypergeometricDistribution0.cumulativeProbability(916)

# Test 3629
# --- translated method: test3629 ---
int0 = 1779
hypergeometricDistribution0 = HypergeometricDistribution(1779, 895, 895)
hypergeometricDistribution0.reseedRandomGenerator(1779)
int1 = 0
double0 = hypergeometricDistribution0.upperCumulativeProbability(0)
double1 = hypergeometricDistribution0.cumulativeProbability((-1))

# Test 3325
# --- translated method: test3325 ---
hypergeometricDistribution0 = HypergeometricDistribution(1779, 895, 895)
hypergeometricDistribution0.reseedRandomGenerator(1779)
double0 = hypergeometricDistribution0.upperCumulativeProbability(0)
double1 = hypergeometricDistribution0.cumulativeProbability((-1))

# Test 10
# --- translated method: test10 ---
int0 = 1779
hypergeometricDistribution0 = HypergeometricDistribution(1779, 895, 895)
hypergeometricDistribution0.reseedRandomGenerator(1779)
double0 = hypergeometricDistribution0.upperCumulativeProbability(0)
double1 = hypergeometricDistribution0.cumulativeProbability((-1))

# Test 2604
# --- translated method: test2604 ---
intArray0 = JArrayJObject((6), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 2498
intArray0[2] = 2278
intArray0[3] = 1689
intArray0[4] = (-4372)
intArray0[5] = 545
well44497a0 = Well44497a(intArray0)
double0 = well44497a0.nextDouble()
float0 = well44497a0.nextFloat()
well44497a0.clear()
hypergeometricDistribution0 = HypergeometricDistribution(well44497a0, 2278, 545, 265)
well44497a0.setSeed(3313)
double1 = hypergeometricDistribution0.getNumericalVariance()
long0 = well44497a0.nextLong(JLong(2498))
int0 = hypergeometricDistribution0.getSampleSize()
double2 = hypergeometricDistribution0.probability(265)
well44497a0.clear()
hypergeometricDistribution0.reseedRandomGenerator(0)
double3 = hypergeometricDistribution0.probability(3313)
double4 = hypergeometricDistribution0.upperCumulativeProbability(265)
int1 = hypergeometricDistribution0.sample()
double5 = hypergeometricDistribution0.cumulativeProbability(1504, 2278)

# Test 1411
# --- translated method: test1411 ---
intArray0 = JArrayJObject((6), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 2498
intArray0[2] = 2278
intArray0[3] = 1689
intArray0[4] = (-4372)
int0 = 545
intArray0[5] = 545
well44497a0 = Well44497a(intArray0)
double0 = well44497a0.nextDouble()
float0 = well44497a0.nextFloat()
well44497a0.clear()
hypergeometricDistribution0 = HypergeometricDistribution(well44497a0, 2278, 545, 265)
well44497a0.setSeed(3313)
double1 = hypergeometricDistribution0.getNumericalVariance()
long0 = well44497a0.nextLong(JLong(2498))
int1 = hypergeometricDistribution0.getSampleSize()
double2 = hypergeometricDistribution0.probability(265)
well44497a0.clear()
hypergeometricDistribution0.reseedRandomGenerator(0)
double3 = hypergeometricDistribution0.probability(3313)
double4 = hypergeometricDistribution0.upperCumulativeProbability(265)
int2 = hypergeometricDistribution0.sample()
int3 = 0
double5 = hypergeometricDistribution0.cumulativeProbability(1504, 2278)

# Test 1800
# --- translated method: test1800 ---
intArray0 = JArrayJObject((6), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 2498
intArray0[2] = 2278
intArray0[3] = 1689
intArray0[4] = (-4372)
intArray0[5] = 545
well44497a0 = Well44497a(intArray0)
double0 = well44497a0.nextGaussian()
double1 = well44497a0.nextDouble()
float0 = well44497a0.nextFloat()
well44497a0.clear()
hypergeometricDistribution0 = HypergeometricDistribution(well44497a0, 2278, 545, 265)
well44497a0.setSeed(3313)
double2 = hypergeometricDistribution0.getNumericalVariance()
long0 = well44497a0.nextLong(JLong(2498))
int0 = hypergeometricDistribution0.getSampleSize()
double3 = hypergeometricDistribution0.probability(265)
well44497a0.clear()
hypergeometricDistribution0.reseedRandomGenerator(0)
double4 = hypergeometricDistribution0.probability(3313)
double5 = hypergeometricDistribution0.upperCumulativeProbability(265)
int1 = hypergeometricDistribution0.sample()
double6 = hypergeometricDistribution0.cumulativeProbability(1504, 2278)

# Test 2270
# --- translated method: test2270 ---
intArray0 = JArrayJObject((6), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 2498
intArray0[2] = 2278
intArray0[3] = 1689
intArray0[4] = (-4352)
intArray0[5] = (-4352)
well44497a0 = Well44497a(intArray0)
double0 = well44497a0.nextDouble()
float0 = well44497a0.nextFloat()
well44497a0.clear()
hypergeometricDistribution0 = HypergeometricDistribution(well44497a0, 2278, 545, 265)
well44497a0.setSeed(3313)
double1 = hypergeometricDistribution0.getNumericalVariance()
long0 = well44497a0.nextLong(JLong(2498))
int0 = hypergeometricDistribution0.getSampleSize()
double2 = hypergeometricDistribution0.probability(265)
well44497a0.clear()
hypergeometricDistribution0.reseedRandomGenerator(0)
double3 = hypergeometricDistribution0.probability(3313)
double4 = hypergeometricDistribution0.upperCumulativeProbability(265)
int1 = hypergeometricDistribution0.sample()
double5 = hypergeometricDistribution0.cumulativeProbability(1504, 2278)

# Test 3138
# --- translated method: test3138 ---
intArray0 = JArrayJObject((6), JClass("JInt"))
intArray0[0] = 0
intArray0[1] = 2498
intArray0[2] = 2278
intArray0[4] = (-4372)
well44497a0 = Well44497a(intArray0)
double0 = well44497a0.nextDouble()
float0 = well44497a0.nextFloat()
well44497a0.clear()
hypergeometricDistribution0 = HypergeometricDistribution(well44497a0, 2278, 545, 265)
well44497a0.setSeed(3313)
double1 = hypergeometricDistribution0.getNumericalVariance()
long0 = well44497a0.nextLong(JLong(2498))
int0 = hypergeometricDistribution0.getSupportUpperBound()
int1 = hypergeometricDistribution0.solveInverseCumulativeProbability(2498, 77, (-291))
double2 = hypergeometricDistribution0.cumulativeProbability(2131, 2672)

# Test 3574
# --- translated method: test3574 ---
int0 = 2278
int1 = 6
hypergeometricDistribution0 = HypergeometricDistribution(2278, 2278, 6)
double0 = hypergeometricDistribution0.upperCumulativeProbability(2278)
int2 = (-2579)
double1 = hypergeometricDistribution0.cumulativeProbability((-2579))

# Test 3361
# --- translated method: test3361 ---
int0 = 2278
int1 = 6
hypergeometricDistribution0 = HypergeometricDistribution(2278, 2278, 6)
double0 = hypergeometricDistribution0.upperCumulativeProbability(2278)
int2 = (-2579)
double1 = hypergeometricDistribution0.cumulativeProbability((-2579))
hypergeometricDistribution0.reseedRandomGenerator(JLong(4499201580859401))
int3 = hypergeometricDistribution0.solveInverseCumulativeProbability(2278, (-25), (-25))
double2 = hypergeometricDistribution0.getNumericalVariance()
double3 = hypergeometricDistribution0.getNumericalVariance()
int4 = hypergeometricDistribution0.getSupportLowerBound()
double4 = hypergeometricDistribution0.cumulativeProbability((-2510))

# Test 3394
# --- translated method: test3394 ---
hypergeometricDistribution0 = HypergeometricDistribution(2278, 2278, 6)
double0 = hypergeometricDistribution0.getNumericalVariance()
double1 = hypergeometricDistribution0.cumulativeProbability((-2579))
hypergeometricDistribution0.reseedRandomGenerator(JLong(4499201580859392))
int0 = hypergeometricDistribution0.solveInverseCumulativeProbability(2278, (-25), (-25))
double2 = hypergeometricDistribution0.getNumericalVariance()
double3 = hypergeometricDistribution0.getNumericalVariance()
int1 = hypergeometricDistribution0.getSupportLowerBound()
double4 = hypergeometricDistribution0.cumulativeProbability((-2510))

# Test 1515
# --- translated method: test1515 ---
int0 = 2278
hypergeometricDistribution0 = HypergeometricDistribution(2278, 2278, 6)
double0 = hypergeometricDistribution0.getNumericalVariance()
int1 = (-2579)
double1 = hypergeometricDistribution0.cumulativeProbability((-2579))
hypergeometricDistribution0.reseedRandomGenerator(JLong(4499201580859392))
int2 = (-25)
int3 = hypergeometricDistribution0.solveInverseCumulativeProbability(2278, (-25), (-25))
double2 = hypergeometricDistribution0.getNumericalVariance()
double3 = hypergeometricDistribution0.getNumericalVariance()
int4 = hypergeometricDistribution0.getSupportLowerBound()
double4 = hypergeometricDistribution0.cumulativeProbability((-2510))

# Test 36
# --- translated method: test36 ---
hypergeometricDistribution0 = HypergeometricDistribution(648, 110, 648)
int0 = hypergeometricDistribution0.sample()
double0 = hypergeometricDistribution0.cumulativeProbability(110, 110)

# Test 2511
# --- translated method: test2511 ---
well19937c0 = Well19937c(1376)
hypergeometricDistribution0 = HypergeometricDistribution(well19937c0, 1376, 1376, 1286)
well19937c0.setSeed(1828)
double0 = hypergeometricDistribution0.cumulativeProbability(1828)

# Test 72
# --- translated method: test72 ---
int0 = 1782
well44497b0 = Well44497b(1782)
long0 = well44497b0.nextLong()
hypergeometricDistribution0 = HypergeometricDistribution(well44497b0, 1782, 0, 0)
float0 = well44497b0.nextFloat()
int1 = hypergeometricDistribution0.sample()
int2 = 0
double0 = hypergeometricDistribution0.upperCumulativeProbability(1)
long1 = well44497b0.nextLong()
float1 = well44497b0.nextFloat()
double1 = hypergeometricDistribution0.cumulativeProbability(0)

# Test 5768
# --- translated method: test5768 ---
int0 = 4266
int1 = 85
hypergeometricDistribution0 = HypergeometricDistribution(4266, 85, 1873)
double0 = hypergeometricDistribution0.probability((-1922))
hypergeometricDistribution0.reseedRandomGenerator(1873)
double1 = hypergeometricDistribution0.cumulativeProbability(1873, 1873)

# Test 4625
# --- translated method: test4625 ---
hypergeometricDistribution0 = HypergeometricDistribution(3173, 230, 604)
intArray0 = hypergeometricDistribution0.sample(2)
hypergeometricDistribution0.reseedRandomGenerator((JLong(-1660)))
int0 = hypergeometricDistribution0.getSupportLowerBound()
int1 = hypergeometricDistribution0.getNumberOfSuccesses()
double0 = hypergeometricDistribution0.cumulativeProbability(2)

# Test 3771
# --- translated method: test3771 ---
byteArray0 = JArrayJObject((6), JClass("JByte"))
byteArray0[1] = JByte(0)
byteArray0[1] = JByte(26)
byteArray0[2] = JByte((-1))
byteArray0[3] = JByte(0)
byteArray0[4] = JByte((-32))
hypergeometricDistribution0 = HypergeometricDistribution(2176, 796, JByte(26))
int0 = hypergeometricDistribution0.sample()
int1 = hypergeometricDistribution0.solveInverseCumulativeProbability(JByte(0), (-1352), JByte(26))
int2 = hypergeometricDistribution0.getSampleSize()
double0 = hypergeometricDistribution0.upperCumulativeProbability(317)
double1 = hypergeometricDistribution0.getNumericalVariance()
double2 = hypergeometricDistribution0.probability((-2773))
double3 = hypergeometricDistribution0.cumulativeProbability(26)

# Test 3084
# --- translated method: test3084 ---
hypergeometricDistribution0 = HypergeometricDistribution(3173, 230, 604)
intArray0 = hypergeometricDistribution0.sample(2)
hypergeometricDistribution0.reseedRandomGenerator((JLong(-1660)))
int0 = hypergeometricDistribution0.getSupportLowerBound()
int1 = hypergeometricDistribution0.getNumberOfSuccesses()
double0 = hypergeometricDistribution0.cumulativeProbability(2)

# Test 60
# --- translated method: test60 ---
hypergeometricDistribution0 = HypergeometricDistribution(72, 72, 2)
int0 = hypergeometricDistribution0.sample()
intArray0 = hypergeometricDistribution0.sample(2)
hypergeometricDistribution0.reseedRandomGenerator((JLong(-1481)))
int1 = hypergeometricDistribution0.getSupportLowerBound()
int2 = hypergeometricDistribution0.getNumberOfSuccesses()
double0 = hypergeometricDistribution0.cumulativeProbability(2)
int3 = 1340
double1 = hypergeometricDistribution0.cumulativeProbability(1340)

# Test 32
# --- translated method: test32_dup1 ---
int0 = 2507
hypergeometricDistribution0 = HypergeometricDistribution(JObject(None, JClass("org.apache.commons.math3.random.RandomGenerator")), 2507, 0, 0)
int1 = hypergeometricDistribution0.inverseCumulativeProbability(1.965737856765605E-94)
double0 = hypergeometricDistribution0.cumulativeProbability(0)

# Test 4293
# --- translated method: test4293 ---
randomGenerator0 = None
hypergeometricDistribution0 = HypergeometricDistribution(JObject(None, JClass("org.apache.commons.math3.random.RandomGenerator")), 4736, 4736, 4736)
double0 = hypergeometricDistribution0.cumulativeProbability(4736)
int0 = hypergeometricDistribution0.getSupportUpperBound()
double1 = hypergeometricDistribution0.getNumericalVariance()
int1 = hypergeometricDistribution0.getSupportLowerBound()
double2 = hypergeometricDistribution0.cumulativeProbability(4736)

# Test 4505
# --- translated method: test4505 ---
hypergeometricDistribution0 = HypergeometricDistribution(1581, 1581, 1581)
double0 = hypergeometricDistribution0.cumulativeProbability(1581)

# Test 3773
# --- translated method: test3773 ---
hypergeometricDistribution0 = HypergeometricDistribution(JObject(None, JClass("org.apache.commons.math3.random.RandomGenerator")), 4736, 4736, 4736)
double0 = hypergeometricDistribution0.cumulativeProbability(4736)

# Test 2406
# --- translated method: test2406 ---
int0 = 1581
hypergeometricDistribution0 = HypergeometricDistribution(1575, 1539, 1539)
double0 = hypergeometricDistribution0.cumulativeProbability(1581)

# Test 250
# --- translated method: test250 ---
int0 = 1581
hypergeometricDistribution0 = HypergeometricDistribution(1581, 1581, 1581)
double0 = hypergeometricDistribution0.cumulativeProbability(1581)
intArray0 = hypergeometricDistribution0.sample(1581)
int1 = hypergeometricDistribution0.getSupportLowerBound()
double1 = hypergeometricDistribution0.cumulativeProbability(1581)

# Test 38
# --- translated method: test38 ---
well19937c0 = Well19937c()
hypergeometricDistribution0 = HypergeometricDistribution(well19937c0, 351, 351, 351)
boolean0 = well19937c0.nextBoolean()
double0 = hypergeometricDistribution0.getNumericalMean()
double1 = hypergeometricDistribution0.cumulativeProbability(351)

# Test 30
# --- translated method: test30 ---
hypergeometricDistribution0 = HypergeometricDistribution(JObject(None, JClass("org.apache.commons.math3.random.RandomGenerator")), 4736, 4736, 4736)
double0 = hypergeometricDistribution0.cumulativeProbability(4736)

# Test 3117
# --- translated method: test3117 ---
hypergeometricDistribution0 = HypergeometricDistribution(1015, 1015, 0)
intArray0 = hypergeometricDistribution0.sample(1015)
double0 = hypergeometricDistribution0.probability(0)
int0 = hypergeometricDistribution0.getNumberOfSuccesses()
int1 = hypergeometricDistribution0.getSupportLowerBound()
double1 = hypergeometricDistribution0.probability((-1246))
int2 = hypergeometricDistribution0.getSupportUpperBound()
int3 = 870
intArray1 = hypergeometricDistribution0.sample(870)
double2 = hypergeometricDistribution0.cumulativeProbability(870)

# Test 3071
# --- translated method: test3071 ---
int0 = 1015
int1 = 0
hypergeometricDistribution0 = HypergeometricDistribution(1015, 1015, 0)
intArray0 = hypergeometricDistribution0.sample(1015)
double0 = hypergeometricDistribution0.probability(0)
int2 = hypergeometricDistribution0.getNumberOfSuccesses()
int3 = hypergeometricDistribution0.getSupportLowerBound()
double1 = hypergeometricDistribution0.probability((-1246))
int4 = hypergeometricDistribution0.getSupportUpperBound()
intArray1 = hypergeometricDistribution0.sample(870)
double2 = hypergeometricDistribution0.cumulativeProbability(870)

# Test 3065
# --- translated method: test3065 ---
int0 = 1015
hypergeometricDistribution0 = HypergeometricDistribution(1015, 1015, 0)
intArray0 = hypergeometricDistribution0.sample(1015)
double0 = hypergeometricDistribution0.probability(0)
int1 = hypergeometricDistribution0.getNumberOfSuccesses()
int2 = hypergeometricDistribution0.getSupportLowerBound()
double1 = hypergeometricDistribution0.probability((-1246))
int3 = hypergeometricDistribution0.getSupportUpperBound()
intArray1 = hypergeometricDistribution0.sample(870)
double2 = hypergeometricDistribution0.cumulativeProbability(870)

# Test 2945
# --- translated method: test2945 ---
int0 = 1015
int1 = 0
hypergeometricDistribution0 = HypergeometricDistribution(1015, 1015, 0)
intArray0 = hypergeometricDistribution0.sample(1015)
double0 = hypergeometricDistribution0.probability(0)
int2 = hypergeometricDistribution0.getNumberOfSuccesses()
int3 = hypergeometricDistribution0.getSupportLowerBound()
double1 = hypergeometricDistribution0.probability((-1246))
int4 = hypergeometricDistribution0.getSupportUpperBound()
intArray1 = hypergeometricDistribution0.sample(870)
double2 = hypergeometricDistribution0.cumulativeProbability(870)

# Test 2385
# --- translated method: test2385 ---
int0 = 1015
int1 = 0
hypergeometricDistribution0 = HypergeometricDistribution(1015, 1015, 0)
intArray0 = hypergeometricDistribution0.sample(1015)
double0 = hypergeometricDistribution0.probability(0)
int2 = hypergeometricDistribution0.getNumberOfSuccesses()
int3 = hypergeometricDistribution0.getSupportLowerBound()
double1 = hypergeometricDistribution0.probability((-1246))
int4 = hypergeometricDistribution0.getSupportUpperBound()
intArray1 = hypergeometricDistribution0.sample(870)
double2 = hypergeometricDistribution0.cumulativeProbability(870)

# Test 3035
# --- translated method: test3035 ---
int0 = 33
hypergeometricDistribution0 = HypergeometricDistribution(1015, 1015, 33)
intArray0 = hypergeometricDistribution0.sample(1015)
int1 = hypergeometricDistribution0.getNumberOfSuccesses()
intArray1 = hypergeometricDistribution0.sample(870)
double0 = hypergeometricDistribution0.cumulativeProbability(870)
double1 = hypergeometricDistribution0.upperCumulativeProbability(870)
double2 = hypergeometricDistribution0.probability(1015)
hypergeometricDistribution0.reseedRandomGenerator(1015)
hypergeometricDistribution0.reseedRandomGenerator(1015)
well44497b0 = Well44497b(intArray0)
hypergeometricDistribution1 = HypergeometricDistribution(well44497b0, 1015, 67, 269)
int2 = hypergeometricDistribution1.sample()
int3 = hypergeometricDistribution1.getSupportUpperBound()
double3 = hypergeometricDistribution0.cumulativeProbability(1015)

# Test 1916
# --- translated method: test1916 ---
int0 = 1015
hypergeometricDistribution0 = HypergeometricDistribution(1015, 1015, 862)
double0 = hypergeometricDistribution0.upperCumulativeProbability((-1008))
intArray0 = hypergeometricDistribution0.sample(1015)
int1 = hypergeometricDistribution0.getSupportUpperBound()
double1 = hypergeometricDistribution0.probability(862)
int2 = hypergeometricDistribution0.getSupportUpperBound()
double2 = hypergeometricDistribution0.cumulativeProbability(1364)

# Test 1093
# --- translated method: test1093 ---
jDKRandomGenerator0 = JDKRandomGenerator()
longStream0 = jDKRandomGenerator0.longs(JLong(1664525), JLong(0), JLong(4499201580859392))
double0 = jDKRandomGenerator0.nextDouble()
hypergeometricDistribution0 = HypergeometricDistribution(jDKRandomGenerator0, 245, 245, 1)
double1 = hypergeometricDistribution0.cumulativeProbability((-1121))
double2 = hypergeometricDistribution0.getNumericalVariance()
int0 = hypergeometricDistribution0.sample()
double3 = hypergeometricDistribution0.calculateNumericalVariance()
double4 = hypergeometricDistribution0.probability(1)
longStream1 = jDKRandomGenerator0.longs()
hypergeometricDistribution1 = HypergeometricDistribution(jDKRandomGenerator0, 835, 1, 245)
int1 = hypergeometricDistribution1.getPopulationSize()
int2 = hypergeometricDistribution0.getSupportUpperBound()
double5 = hypergeometricDistribution0.cumulativeProbability(621)

# Test 712
# --- translated method: test712 ---
jDKRandomGenerator0 = JDKRandomGenerator()
int0 = 245
longStream0 = jDKRandomGenerator0.longs(JLong(1664525), JLong(0), JLong(4499201580859392))
double0 = jDKRandomGenerator0.nextDouble()
hypergeometricDistribution0 = HypergeometricDistribution(jDKRandomGenerator0, 245, 245, 1)
double1 = hypergeometricDistribution0.cumulativeProbability((-1121))
double2 = hypergeometricDistribution0.getNumericalVariance()
int1 = hypergeometricDistribution0.sample()
int2 = hypergeometricDistribution0.getSupportLowerBound()
double3 = hypergeometricDistribution0.calculateNumericalVariance()
double4 = hypergeometricDistribution0.probability(1)
longStream1 = jDKRandomGenerator0.longs()
hypergeometricDistribution1 = HypergeometricDistribution(jDKRandomGenerator0, 835, 1, 245)
int3 = hypergeometricDistribution1.getPopulationSize()
int4 = hypergeometricDistribution0.getSupportUpperBound()
double5 = hypergeometricDistribution0.cumulativeProbability(621)

# Test 2425
# --- translated method: test2425 ---
well44497b0 = Well44497b(JLong(0))
double0 = well44497b0.nextGaussian()
int0 = well44497b0.nextInt()
hypergeometricDistribution0 = HypergeometricDistribution(well44497b0, 2, 2, 2)
long0 = well44497b0.nextLong()
int1 = hypergeometricDistribution0.sample()
double1 = hypergeometricDistribution0.cumulativeProbability(2)
float0 = well44497b0.nextFloat()
double2 = hypergeometricDistribution0.probability((-3478))
well44497b0.setSeed(JLong(0))
int2 = well44497b0.nextInt()
double3 = hypergeometricDistribution0.cumulativeProbability((-1024397512), 1216)
double4 = hypergeometricDistribution0.upperCumulativeProbability(0)
double5 = hypergeometricDistribution0.upperCumulativeProbability(0)
int3 = hypergeometricDistribution0.getSupportLowerBound()
double6 = hypergeometricDistribution0.getNumericalVariance()
int4 = hypergeometricDistribution0.getNumberOfSuccesses()
int5 = hypergeometricDistribution0.getNumberOfSuccesses()
double7 = hypergeometricDistribution0.cumulativeProbability(2)

# Test 38
# --- translated method: test38_dup1 ---
jDKRandomGenerator0 = JDKRandomGenerator()
int0 = 245
longStream0 = jDKRandomGenerator0.longs(JLong(1664525), JLong(0), JLong(4499201580859392))
hypergeometricDistribution0 = HypergeometricDistribution(jDKRandomGenerator0, 245, 245, 1)
double0 = hypergeometricDistribution0.cumulativeProbability((-1121))

# Test 2343
# --- translated method: test2343 ---
well512a0 = Well512a()
int0 = 775
hypergeometricDistribution0 = HypergeometricDistribution(775, 358, 358)
int1 = hypergeometricDistribution0.sample()
int2 = hypergeometricDistribution0.getNumberOfSuccesses()
double0 = hypergeometricDistribution0.upperCumulativeProbability(358)
double1 = hypergeometricDistribution0.probability((-1106))
int3 = (-392)
int4 = (-542)
int5 = hypergeometricDistribution0.solveInverseCumulativeProbability(1.6581691380125367E-231, (-392), (-542))
int6 = (-1)
double2 = hypergeometricDistribution0.cumulativeProbability((-1), 166)

# Test 1632
# --- translated method: test1632 ---
well512a0 = Well512a()
int0 = 775
hypergeometricDistribution0 = HypergeometricDistribution(775, 358, 358)
int1 = hypergeometricDistribution0.sample()
int2 = hypergeometricDistribution0.getNumberOfSuccesses()
double0 = hypergeometricDistribution0.upperCumulativeProbability(358)
double1 = hypergeometricDistribution0.probability((-1106))
int3 = (-542)
int4 = hypergeometricDistribution0.solveInverseCumulativeProbability(1.6581691380125367E-231, (-392), (-542))
int5 = (-1)
double2 = hypergeometricDistribution0.cumulativeProbability((-1), 166)

# Test 5057
# --- translated method: test5057 ---
intArray0 = JArrayJObject((0), JClass("JInt"))
well1024a0 = Well1024a(intArray0)
byteArray0 = JArrayJObject((6), JClass("JByte"))
byteArray0[0] = JByte(21)
byteArray0[1] = JByte((-99))
byteArray0[2] = JByte(122)
byteArray0[3] = JByte((-1))
byteArray0[4] = JByte(39)
byteArray0[5] = JByte((-1))
well1024a0.nextBytes(byteArray0)
int0 = well1024a0.nextInt()
int1 = well1024a0.nextInt()
long0 = well1024a0.nextLong()
hypergeometricDistribution0 = HypergeometricDistribution(well1024a0, 1860, 0, 374)
double0 = hypergeometricDistribution0.getNumericalVariance()
hypergeometricDistribution0.reseedRandomGenerator(1860)
double1 = hypergeometricDistribution0.cumulativeProbability(JInt(JByte(80)))

# Test 5003
# --- translated method: test5003 ---
intArray0 = JArrayJObject((0), JClass("JInt"))
well1024a0 = Well1024a(intArray0)
byteArray0 = JArrayJObject((6), JClass("JByte"))
byteArray0[0] = JByte(21)
byteArray0[1] = JByte((-99))
byteArray0[2] = JByte(122)
byteArray0[3] = JByte(122)
byteArray0[4] = JByte(39)
byteArray0[5] = JByte((-1))
well1024a0.nextBytes(byteArray0)
int0 = well1024a0.nextInt()
int1 = well1024a0.nextInt()
double0 = well1024a0.nextGaussian()
long0 = well1024a0.nextLong()
hypergeometricDistribution0 = HypergeometricDistribution(well1024a0, 1861, 0, 374)
double1 = hypergeometricDistribution0.getNumericalVariance()
hypergeometricDistribution0.reseedRandomGenerator(1861)
double2 = hypergeometricDistribution0.probability(1420)
double3 = hypergeometricDistribution0.cumulativeProbability(JInt(JByte(80)))
int2 = well1024a0.nextInt()
double4 = hypergeometricDistribution0.getNumericalVariance()
int3 = hypergeometricDistribution0.getPopulationSize()
double5 = hypergeometricDistribution0.cumulativeProbability(1133)

# Test 4882
# --- translated method: test4882 ---
intArray0 = JArrayJObject((0), JClass("JInt"))
well1024a0 = Well1024a(intArray0)
byteArray0 = JArrayJObject((6), JClass("JByte"))
byteArray0[0] = JByte(21)
byteArray0[1] = JByte((-99))
byteArray0[2] = JByte(122)
byteArray0[3] = JByte((-1))
byteArray0[4] = JByte(39)
byteArray0[5] = JByte((-1))
well1024a0.nextBytes(byteArray0)
int0 = well1024a0.nextInt()
int1 = well1024a0.nextInt()
double0 = well1024a0.nextGaussian()
long0 = well1024a0.nextLong()
hypergeometricDistribution0 = HypergeometricDistribution(well1024a0, 1860, 0, 374)
double1 = hypergeometricDistribution0.getNumericalVariance()
hypergeometricDistribution0.reseedRandomGenerator(1860)
double2 = hypergeometricDistribution0.cumulativeProbability(JInt(JByte(80)))

# Test 4827
# --- translated method: test4827 ---
intArray0 = JArrayJObject((0), JClass("JInt"))
well1024a0 = Well1024a(intArray0)
byteArray0 = JArrayJObject((6), JClass("JByte"))
byteArray0[0] = JByte(21)
byteArray0[1] = JByte((-99))
byteArray0[2] = JByte(122)
byteArray0[3] = JByte((-1))
byteArray0[4] = JByte(39)
byteArray0[5] = JByte((-1))
well1024a0.nextBytes(byteArray0)
int0 = well1024a0.nextInt()
int1 = well1024a0.nextInt()
double0 = well1024a0.nextGaussian()
long0 = well1024a0.nextLong()
hypergeometricDistribution0 = HypergeometricDistribution(well1024a0, 1861, 0, 374)
double1 = hypergeometricDistribution0.getNumericalVariance()
hypergeometricDistribution0.reseedRandomGenerator(1861)
double2 = hypergeometricDistribution0.cumulativeProbability(JInt(JByte(80)))

# Test 3460
# --- translated method: test3460 ---
intArray0 = JArrayJObject((0), JClass("JInt"))
well1024a0 = Well1024a(intArray0)
byteArray0 = JArrayJObject((6), JClass("JByte"))
byteArray0[0] = JByte(21)
byteArray0[1] = JByte((-99))
byteArray0[2] = JByte(122)
byteArray0[3] = JByte((-1))
byteArray0[4] = JByte(39)
byteArray0[5] = JByte((-1))
well1024a0.nextBytes(byteArray0)
int0 = well1024a0.nextInt()
int1 = well1024a0.nextInt()
double0 = well1024a0.nextGaussian()
long0 = well1024a0.nextLong()
hypergeometricDistribution0 = HypergeometricDistribution(well1024a0, 1861, 0, 374)
double1 = hypergeometricDistribution0.getNumericalVariance()
hypergeometricDistribution0.reseedRandomGenerator(1861)
double2 = hypergeometricDistribution0.cumulativeProbability(JInt(JByte(80)))

# Test 4849
# --- translated method: test4849 ---
well512a0 = Well512a()
int0 = 358
hypergeometricDistribution0 = HypergeometricDistribution(775, 358, 358)
int1 = hypergeometricDistribution0.getNumberOfSuccesses()
int2 = hypergeometricDistribution0.getSupportLowerBound()
well512a1 = Well512a()
well512a1.setSeed((JLong(-1756)))
int3 = 157
double0 = hypergeometricDistribution0.cumulativeProbability(157)

# Test 1824
# --- translated method: test1824 ---
hypergeometricDistribution0 = HypergeometricDistribution(151, 2, 1)
int0 = hypergeometricDistribution0.solveInverseCumulativeProbability(2, 1, (-1788))
double0 = hypergeometricDistribution0.upperCumulativeProbability(2)
double1 = hypergeometricDistribution0.probability(2)
double2 = hypergeometricDistribution0.cumulativeProbability(151)

# Test 3300
# --- translated method: test3300 ---
hypergeometricDistribution0 = HypergeometricDistribution(1705, 1705, 1705)
int0 = hypergeometricDistribution0.sample()
double0 = hypergeometricDistribution0.getNumericalVariance()
double1 = hypergeometricDistribution0.calculateNumericalVariance()
int1 = hypergeometricDistribution0.getSupportLowerBound()
int2 = hypergeometricDistribution0.inverseCumulativeProbability(0.0)
int3 = hypergeometricDistribution0.inverseCumulativeProbability(0.0)
hypergeometricDistribution0.reseedRandomGenerator(JLong(2819561105158720014))
double2 = hypergeometricDistribution0.cumulativeProbability(1705)

# Test 4688
# --- translated method: test4688 ---
intArray0 = JArrayJObject((0), JClass("JInt"))
well1024a0 = Well1024a(intArray0)
byteArray0 = JArrayJObject((6), JClass("JByte"))
byteArray0[0] = JByte(21)
byteArray0[1] = JByte((-99))
byteArray0[2] = JByte(122)
boolean0 = well1024a0.nextBoolean()
byteArray0[3] = JByte((-1))
byteArray0[4] = JByte(39)
byteArray0[5] = JByte((-1))
well1024a0.nextBytes(byteArray0)
int0 = well1024a0.nextInt()
int1 = well1024a0.nextInt()
double0 = well1024a0.nextGaussian()
long0 = well1024a0.nextLong()
hypergeometricDistribution0 = HypergeometricDistribution(well1024a0, 1861, 0, 374)
double1 = hypergeometricDistribution0.getNumericalVariance()
hypergeometricDistribution0.reseedRandomGenerator(1861)
double2 = hypergeometricDistribution0.cumulativeProbability(JInt(JByte(120)))
