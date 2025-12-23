# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_7\PassingTests.java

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
from java.math import BigDecimal
from java.math import BigInteger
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
from org.apache.commons.lang3.math import NumberUtils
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

# Test 5006
# --- translated method: test5006 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 1638
# --- translated method: test1638 ---
byteArray0 = JArrayJObject((4), JClass("JByte"))
byteArray0[0] = JByte((-1))
byteArray0[1] = JByte((-22))
byteArray0[2] = JByte(57)
byteArray0[3] = JByte((-64))
byte0 = NumberUtils.min(byteArray0)
byte1 = NumberUtils.max(byteArray0)
string0 = None
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 1191
# --- translated method: test1191 ---
int0 = NumberUtils.toInt(JObject(None, JClass("java.lang.String")))
int1 = NumberUtils.max((-181730665), 0, (-181730665))
boolean0 = NumberUtils.isDigits(JObject(None, JClass("java.lang.String")))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 12544
# --- translated method: test12544 ---
number0 = NumberUtils.createNumber("-0")

# Test 4704
# --- translated method: test4704 ---
number0 = NumberUtils.createNumber("-0")

# Test 1592
# --- translated method: test1592 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))
shortArray0 = JArrayJObject((7), JClass("JShort"))
shortArray0[0] = JShort(27899)
shortArray0[1] = JShort((-228))
shortArray0[2] = JShort(1160)
shortArray0[3] = JShort(2004)
shortArray0[4] = JShort(108)
shortArray0[5] = JShort((-2780))
shortArray0[6] = JShort((-63))
short0 = NumberUtils.min(shortArray0)
number1 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 23037
# --- translated method: test23037 ---
string0 = "0D"
number0 = NumberUtils.createNumber("0D")

# Test 1655
# --- translated method: test1655 ---
byte0 = NumberUtils.toByte(JObject(None, JClass("java.lang.String")))
longArray0 = JArrayJObject((2), JClass("JLong"))
longArray0[0] = JLong(JByte(0))
longArray0[1] = JLong(JByte(0))
long0 = NumberUtils.min(longArray0)
float0 = NumberUtils.toFloat(JObject(None, JClass("java.lang.String")))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 1102
# --- translated method: test1102 ---
byte0 = NumberUtils.toByte(JObject(None, JClass("java.lang.String")))
longArray0 = JArrayJObject((2), JClass("JLong"))
longArray0[0] = JLong(JByte(0))
longArray0[1] = JLong(JByte(0))
long0 = NumberUtils.min(longArray0)
float0 = NumberUtils.toFloat(JObject(None, JClass("java.lang.String")))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 22404
# --- translated method: test22404 ---
number0 = NumberUtils.createNumber("-0")

# Test 19802
# --- translated method: test19802 ---
number0 = NumberUtils.createNumber("-0")

# Test 6684
# --- translated method: test6684 ---
number0 = NumberUtils.createNumber("0")

# Test 735
# --- translated method: test735 ---
number0 = NumberUtils.createNumber("0")

# Test 18307
# --- translated method: test18307 ---
number0 = NumberUtils.createNumber(".1")

# Test 17254
# --- translated method: test17254 ---
number0 = NumberUtils.createNumber(".1")

# Test 23807
# --- translated method: test23807 ---
number0 = NumberUtils.createNumber(".1")

# Test 18209
# --- translated method: test18209 ---
float0 = NumberUtils.FLOAT_ZERO
number0 = NumberUtils.createNumber(".1")

# Test 2099
# --- translated method: test2099 ---
short0 = NumberUtils.toShort("i1")
floatArray0 = JArrayJObject((4), JClass("JFloat"))
floatArray0[0] = JFloat(1.0)
double0 = NumberUtils.max(JDouble(JFloat(1.0)), JDouble(JFloat(1.0)), (-2017.1618669297))
string0 = None
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 6832
# --- translated method: test6832 ---
intArray0 = JArrayJObject((6), JClass("JInt"))
intArray0[0] = 2257
intArray0[1] = (-1255)
intArray0[2] = 3801
intArray0[3] = 100
intArray0[4] = 2
intArray0[5] = 1767
int0 = NumberUtils.max(intArray0)
integer0 = Integer(3801)
int1 = NumberUtils.min(3801, (-2758), (-2758))
int2 = NumberUtils.max(1767, 3801, 0)
number0 = NumberUtils.createNumber("0x8")

# Test 13378
# --- translated method: test13378 ---
number0 = NumberUtils.createNumber("238")

# Test 1511
# --- translated method: test1511 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))
short0 = NumberUtils.toShort(JObject(None, JClass("java.lang.String")), JShort(3201))
double0 = NumberUtils.max(0.0, 619.46, JDouble(JShort(3201)))
shortArray0 = JArrayJObject((6), JClass("JShort"))
shortArray0[0] = JShort(3201)
shortArray0[1] = JShort(3201)
shortArray0[2] = JShort(3201)
shortArray0[3] = JShort(3201)
shortArray0[4] = JShort(3201)
shortArray0[5] = JShort(48)
short1 = NumberUtils.min(shortArray0)
string0 = "iU/Dfk2U#O7$C:3gUBO"
number1 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 1193
# --- translated method: test1193 ---
int0 = NumberUtils.max((-966), (-1), (-1))
bigInteger0 = NumberUtils.createBigInteger(JObject(None, JClass("java.lang.String")))
short0 = JShort(2726)
short1 = NumberUtils.toShort("", JShort(2726))
floatArray0 = JArrayJObject((6), JClass("JFloat"))
floatArray0[0] = JFloat((-1))
floatArray0[1] = JFloat(JShort(2726))
floatArray0[2] = JFloat((-1))
floatArray0[3] = JFloat((-966))
floatArray0[4] = JFloat(1520.05)
floatArray0[5] = JFloat(1520.05)
float0 = NumberUtils.min(floatArray0)
number0 = NumberUtils.createNumber("0xdef")

# Test 4073
# --- translated method: test4073 ---
float0 = NumberUtils.toFloat("pEn0+")
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 12789
# --- translated method: test12789 ---
string0 = "-0Xe"
number0 = NumberUtils.createNumber("-0Xe")

# Test 3998
# --- translated method: test3998 ---
boolean0 = NumberUtils.isNumber(JObject(None, JClass("java.lang.String")))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 2875
# --- translated method: test2875 ---
boolean0 = NumberUtils.isNumber("")
string0 = "9"
number0 = NumberUtils.createNumber("9")

# Test 917
# --- translated method: test917 ---
string0 = "-0x"
intArray0 = JArrayJObject((5), JClass("JInt"))
intArray0[0] = (-2742)
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 21764
# --- translated method: test21764 ---
string0 = "0Xef"
number0 = NumberUtils.createNumber("0Xef")

# Test 10579
# --- translated method: test10579 ---
number0 = NumberUtils.createNumber("3")

# Test 1293
# --- translated method: test1293 ---
number0 = NumberUtils.createNumber("0")

# Test 2351
# --- translated method: test2351 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 4122
# --- translated method: test4122 ---
float0 = NumberUtils.createFloat(JObject(None, JClass("java.lang.String")))
number0 = NumberUtils.createNumber("4")

# Test 21256
# --- translated method: test21256 ---
string0 = "-0"
number0 = NumberUtils.createNumber("-0")

# Test 4305
# --- translated method: test4305 ---
intArray0 = JArrayJObject((8), JClass("JInt"))
intArray0[0] = 4
intArray0[1] = (-360)
intArray0[2] = (-187)
intArray0[3] = 100
intArray0[4] = 100
intArray0[5] = 48
intArray0[6] = (-11)
intArray0[7] = 2335
int0 = NumberUtils.min(intArray0)
boolean0 = NumberUtils.isDigits("...")
number0 = NumberUtils.createNumber("0x64")

# Test 22236
# --- translated method: test22236 ---
number0 = NumberUtils.createNumber("6.")

# Test 12726
# --- translated method: test12726 ---
longArray0 = JArrayJObject((2), JClass("JLong"))
longArray0[0] = (JLong(-2))
long0 = Long((JLong(-2)))
number0 = NumberUtils.createNumber("-0")

# Test 3508
# --- translated method: test3508 ---
short0 = NumberUtils.toShort(JObject(None, JClass("java.lang.String")))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 4588
# --- translated method: test4588 ---
int0 = NumberUtils.toInt(JObject(None, JClass("java.lang.String")))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 25483
# --- translated method: test25483 ---
string0 = "78"
number0 = NumberUtils.createNumber("78")

# Test 16394
# --- translated method: test16394 ---
number0 = NumberUtils.createNumber("78")

# Test 1674
# --- translated method: test1674 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 4893
# --- translated method: test4893 ---
byte0 = JByte(104)
byte1 = NumberUtils.max(JByte((-111)), JByte(16), JByte(104))
shortArray0 = JArrayJObject((1), JClass("JShort"))
shortArray0[0] = JShort(JByte(104))
short0 = NumberUtils.max(shortArray0)
byte2 = NumberUtils.min(JByte((-111)), JByte((-111)), JByte(69))
string0 = "Threshold must not be negative"
int0 = NumberUtils.toInt("Threshold must not be negative", JInt(JShort(104)))
short1 = NumberUtils.max(shortArray0)
double0 = NumberUtils.toDouble("Threshold must not be negative")
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 4389
# --- translated method: test4389 ---
int0 = NumberUtils.max((-2016), (-2016), (-1385))
byte0 = NumberUtils.toByte("xMk^p")
float0 = NumberUtils.max(JFloat((-2016)), JFloat(0), JFloat((-1385)))
string0 = "b)[+C8?2~]s"
int1 = NumberUtils.toInt("b)[+C8?2~]s")
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 1794
# --- translated method: test1794 ---
intArray0 = JArrayJObject((3), JClass("JInt"))
intArray0[0] = 108
number0 = NumberUtils.createNumber_orig("0x1")
int0 = NumberUtils.toInt("0x1", 108)
int1 = NumberUtils.toInt("0x1", 108)
byte0 = NumberUtils.toByte(JObject(None, JClass("java.lang.String")))
number1 = NumberUtils.createNumber_orig("0x1")
int2 = NumberUtils.toInt("0x1", 108)
short0 = NumberUtils.max(JShort((-203)), JShort(101), JShort(1027))
number2 = NumberUtils.createNumber_orig(JObject(None, JClass("java.lang.String")))
long0 = NumberUtils.createLong(JObject(None, JClass("java.lang.String")))
number3 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 5893
# --- translated method: test5893 ---
longArray0 = JArrayJObject((1), JClass("JLong"))
longArray0[0] = JLong(1)
long0 = NumberUtils.min(longArray0)
byte0 = NumberUtils.max(JByte((-110)), JByte((-110)), JByte(88))
byte1 = Byte(JByte((-110)))
long1 = NumberUtils.toLong("Po")
number0 = NumberUtils.createNumber("-0xdef")

# Test 16804
# --- translated method: test16804 ---
number0 = NumberUtils.createNumber_orig("18")
number1 = NumberUtils.createNumber("18")

# Test 4296
# --- translated method: test4296 ---
string0 = "-0xdef"
number0 = NumberUtils.createNumber("-0xdef")

# Test 15084
# --- translated method: test15084 ---
number0 = NumberUtils.createNumber("-0")

# Test 14986
# --- translated method: test14986 ---
string0 = "-0"
number0 = NumberUtils.createNumber("-0")

# Test 17203
# --- translated method: test17203 ---
number0 = NumberUtils.createNumber("1.")

# Test 8674
# --- translated method: test8674 ---
floatArray0 = JArrayJObject((3), JClass("JFloat"))
floatArray0[0] = JFloat(0.0)
floatArray0[1] = (JFloat(-2705.8867))
double0 = NumberUtils.max(JDouble((JFloat(-2705.8867))), JDouble((JFloat(-2705.8867))), 0.0)
number0 = NumberUtils.createNumber("1.")

# Test 6117
# --- translated method: test6117 ---
floatArray0 = JArrayJObject((3), JClass("JFloat"))
floatArray0[0] = JFloat(0.0)
floatArray0[1] = (JFloat(-2705.8867))
floatArray0[2] = (JFloat(-2705.8867))
byte0 = NumberUtils.min(JByte(16), JByte(16), JByte(16))
int0 = NumberUtils.toInt("The Array must not be None")
double0 = NumberUtils.max(462.600820607, 462.600820607, JDouble(JByte(16)))
number0 = NumberUtils.createNumber("1.")

# Test 738
# --- translated method: test738 ---
integer0 = NumberUtils.createInteger(JObject(None, JClass("java.lang.String")))
int0 = NumberUtils.toInt("")
short0 = NumberUtils.toShort("", JShort(120))
boolean0 = NumberUtils.isDigits("")
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 467
# --- translated method: test467 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 20842
# --- translated method: test20842 ---
number0 = NumberUtils.createNumber("JFloat(-0)")

# Test 4483
# --- translated method: test4483 ---
string0 = ".eqL_./"
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 2739
# --- translated method: test2739 ---
short0 = JShort(411)
short1 = NumberUtils.min(JShort(411), JShort((-184)), JShort(411))
string0 = "7"
number0 = NumberUtils.createNumber("7")

# Test 1893
# --- translated method: test1893 ---
number0 = NumberUtils.createNumber_orig(JObject(None, JClass("java.lang.String")))
int0 = NumberUtils.toInt("Gk$)]or ?8ys4")
number1 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 26
# --- translated method: test26 ---
longArray0 = JArrayJObject((3), JClass("JLong"))
longArray0[0] = JLong(2773)
longArray0[1] = JLong(256)
longArray0[2] = JLong(1)
long0 = NumberUtils.min(longArray0)
bigDecimal0 = NumberUtils.createBigDecimal(JObject(None, JClass("java.lang.String")))
float0 = NumberUtils.min(JFloat(0.0), JFloat(JLong(1)), (JFloat(-2568.52)))
long1 = NumberUtils.max(longArray0)
double0 = NumberUtils.max(1.0, JDouble(JLong(2773)), 2170.0)
float1 = NumberUtils.min(JFloat(0.0), (JFloat(-2568.52)), JFloat(JLong(2773)))
short0 = NumberUtils.min(JShort((-515)), JShort(2), JShort((-515)))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))
numberUtils0 = NumberUtils()
number1 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 18937
# --- translated method: test18937 ---
number0 = NumberUtils.createNumber("-0")

# Test 17383
# --- translated method: test17383 ---
number0 = NumberUtils.createNumber("-0")

# Test 21782
# --- translated method: test21782 ---
number0 = NumberUtils.createNumber("-0")

# Test 23231
# --- translated method: test23231 ---
number0 = NumberUtils.createNumber("-0")

# Test 2848
# --- translated method: test2848 ---
int0 = NumberUtils.max((-2654), 1312, 1312)
short0 = NumberUtils.max(JShort(70), JShort(70), JShort(16))
byte0 = NumberUtils.toByte("l+vba#W.Pl", JByte(31))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 18635
# --- translated method: test18635 ---
number0 = NumberUtils.createNumber(".0")

# Test 5836
# --- translated method: test5836 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 21040
# --- translated method: test21040 ---
number0 = NumberUtils.createNumber("-0")

# Test 7964
# --- translated method: test7964 ---
float0 = NumberUtils.toFloat("N]UB{j|F")
number0 = NumberUtils.createNumber("0Xef")

# Test 5903
# --- translated method: test5903 ---
number0 = NumberUtils.createNumber("3")

# Test 5691
# --- translated method: test5691 ---
number0 = NumberUtils.createNumber("3")

# Test 3000
# --- translated method: test3000 ---
byteArray0 = JArrayJObject((3), JClass("JByte"))
byteArray0[1] = JByte((-30))
byteArray0[2] = JByte((-90))
boolean0 = NumberUtils.isDigits(JObject(None, JClass("java.lang.String")))
short0 = NumberUtils.toShort(JObject(None, JClass("java.lang.String")))
boolean1 = NumberUtils.isNumber("|)F.")
number0 = NumberUtils.createNumber("-0X3")

# Test 2927
# --- translated method: test2927 ---
number0 = NumberUtils.createNumber("3")

# Test 697
# --- translated method: test697 ---
string0 = "5"
number0 = NumberUtils.createNumber("5")

# Test 1703
# --- translated method: test1703 ---
shortArray0 = JArrayJObject((4), JClass("JShort"))
shortArray0[0] = JShort(0)
shortArray0[1] = JShort((-1305))
number0 = NumberUtils.createNumber("9")

# Test 1201
# --- translated method: test1201 ---
short0 = NumberUtils.min(JShort(377), JShort(2708), JShort(377))
int0 = NumberUtils.toInt("~X&GZ= $^pe3^nQ'(")
boolean0 = NumberUtils.isNumber("~X&GZ= $^pe3^nQ'(")
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 1868
# --- translated method: test1868 ---
byteArray0 = JArrayJObject((1), JClass("JByte"))
byteArray0[0] = JByte((-1))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 16412
# --- translated method: test16412 ---
byte0 = NumberUtils.toByte(JObject(None, JClass("java.lang.String")))
number0 = NumberUtils.createNumber("-0xd3")

# Test 8314
# --- translated method: test8314 ---
int0 = NumberUtils.min(2998, 2998, 2998)
numberUtils0 = NumberUtils()
short0 = Short(JShort(numberUtils0.BYTE_ZERO))
short1 = NumberUtils.min(JShort((-1214)), JShort((-5285)), JShort(69))
byte0 = NumberUtils.toByte(JObject(None, JClass("java.lang.String")))
number0 = NumberUtils.createNumber("-0xd3")

# Test 1718
# --- translated method: test1718 ---
boolean0 = NumberUtils.isNumber("-0X")
byte0 = NumberUtils.toByte("-0X")
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 13458
# --- translated method: test13458 ---
number0 = NumberUtils.createNumber("-0xe")

# Test 20051
# --- translated method: test20051 ---
number0 = NumberUtils.createNumber("-0xe")

# Test 22092
# --- translated method: test22092 ---
number0 = NumberUtils.createNumber("-0xe")

# Test 22120
# --- translated method: test22120 ---
number0 = NumberUtils.createNumber("0D")

# Test 4656
# --- translated method: test4656 ---
int0 = NumberUtils.toInt("^?fu-_p>:A")
string0 = None
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 6
# --- translated method: test6 ---
numberUtils0 = NumberUtils()
string0 = "A blank string is not a valid number"
float0 = NumberUtils.toFloat("A blank string is not a valid number")
shortArray0 = JArrayJObject((3), JClass("JShort"))
string1 = None
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 17452
# --- translated method: test17452 ---
number0 = NumberUtils.createNumber(".3")

# Test 3512
# --- translated method: test3512 ---
number0 = NumberUtils.createNumber(".3")

# Test 1681
# --- translated method: test1681 ---
numberUtils0 = NumberUtils()
number0 = NumberUtils.createNumber(".3")

# Test 21819
# --- translated method: test21819 ---
integer0 = NumberUtils.INTEGER_ONE
string0 = "i`eG[gPi'aJdf>XMwf"
number0 = NumberUtils.createNumber("-0")

# Test 8876
# --- translated method: test8876 ---
number0 = NumberUtils.createNumber("-0")

# Test 14064
# --- translated method: test14064 ---
number0 = NumberUtils.createNumber("-0")

# Test 6692
# --- translated method: test6692 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))
double0 = NumberUtils.toDouble("-0XThe rray must not be None", 2550.138)
number1 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 4813
# --- translated method: test4813 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 3845
# --- translated method: test3845 ---
numberUtils0 = NumberUtils()
number0 = NumberUtils.createNumber("4")

# Test 15093
# --- translated method: test15093 ---
number0 = NumberUtils.createNumber("1")

# Test 14296
# --- translated method: test14296 ---
byte0 = NumberUtils.toByte("ef", JByte((-11)))
number0 = NumberUtils.createNumber("1")
