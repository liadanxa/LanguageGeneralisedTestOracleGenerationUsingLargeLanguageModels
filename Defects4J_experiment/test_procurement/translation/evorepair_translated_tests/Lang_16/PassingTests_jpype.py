# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_16\PassingTests.java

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

# Test 15483
# --- translated method: test15483 ---
number0 = NumberUtils.createNumber("0")

# Test 15879
# --- translated method: test15879 ---
string0 = "0"
number0 = NumberUtils.createNumber("0")

# Test 14508
# --- translated method: test14508 ---
number0 = NumberUtils.createNumber("0")

# Test 13586
# --- translated method: test13586 ---
number0 = NumberUtils.createNumber("0")

# Test 2123
# --- translated method: test2123 ---
int0 = NumberUtils.min(1528, (-1), 2725)
boolean0 = NumberUtils.isNumber(JObject(None, JClass("java.lang.String")))
byte0 = NumberUtils.min(JByte(5), JByte((-35)), JByte(1))
int1 = NumberUtils.min((-1), 1, 372)
numberUtils0 = NumberUtils()
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))
boolean1 = NumberUtils.isDigits("Threshold must not be negative")
bigInteger0 = NumberUtils.createBigInteger(JObject(None, JClass("java.lang.String")))
number1 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 8776
# --- translated method: test8776 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 12926
# --- translated method: test12926 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 12580
# --- translated method: test12580 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 13696
# --- translated method: test13696 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 3058
# --- translated method: test3058 ---
string0 = "--b-yk/.$W1=?(\\u\\-`"
double0 = NumberUtils.toDouble(string0, JDouble(JShort(0)))
shortArray0 = JArrayJObject((8), JClass("JShort"))
shortArray0[0] = JShort((-1826))
shortArray0[1] = JShort(0)
shortArray0[2] = JShort((-1826))
shortArray0[3] = JShort((-1826))
shortArray0[4] = JShort(0)
shortArray0[6] = JShort(0)
shortArray0[7] = JShort(0)
short0 = NumberUtils.min(shortArray0)
boolean0 = NumberUtils.isDigits(string0)
short1 = NumberUtils.max(shortArray0)
number0 = NumberUtils.createNumber(string0)

# Test 13195
# --- translated method: test13195 ---
string0 = "\"6-1FTp#IW4"
long0 = NumberUtils.toLong("\"6-1FTp#IW4", JLong(1))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 13223
# --- translated method: test13223 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 1018
# --- translated method: test1018 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 13431
# --- translated method: test13431 ---
string0 = "JFloat(0)"
float0 = NumberUtils.FLOAT_MINUS_ONE
number0 = NumberUtils.createNumber("JFloat(0)")

# Test 12886
# --- translated method: test12886 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 11649
# --- translated method: test11649 ---
number0 = NumberUtils.createNumber_original(JObject(None, JClass("java.lang.String")))
long0 = NumberUtils.toLong("0XMinimum abbreviation width is 4", (JLong(-612)))
long1 = Long((JLong(-612)))
number1 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 13363
# --- translated method: test13363 ---
string0 = None
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 6069
# --- translated method: test6069 ---
byte0 = NumberUtils.min(JByte(43), JByte(43), JByte(43))
float0 = NumberUtils.toFloat(JObject(None, JClass("java.lang.String")), JFloat(JByte(43)))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 12322
# --- translated method: test12322 ---
float0 = NumberUtils.toFloat("q._V%M", (JFloat(-3.6434193)))
float1 = Float((JFloat(-3.6434193)))
number0 = NumberUtils.createNumber("--S~2Gh6O~>(")

# Test 6275
# --- translated method: test6275 ---
float0 = NumberUtils.toFloat("q._V%M", (JFloat(-3.6434193)))
float1 = NumberUtils.toFloat("NFD", (JFloat(-3.6434193)))
long0 = NumberUtils.toLong("$+ae\u0000hdbA7FE7S;_", JLong(622))
long1 = Long(JLong(622))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 11958
# --- translated method: test11958 ---
float0 = NumberUtils.toFloat("--X$:p;'dd")
number0 = NumberUtils.createNumber("--X$:p;'dd")

# Test 1615
# --- translated method: test1615 ---
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = 1.0
doubleArray0[1] = (-1.0)
doubleArray0[2] = 479.3690238319
doubleArray0[3] = (-1.0)
floatArray0 = JArrayJObject((4), JClass("JFloat"))
floatArray0[0] = JFloat(250.338)
floatArray0[1] = JFloat(766.8668)
floatArray0[2] = JFloat(0.0)
floatArray0[3] = JFloat(2112.1655)
float0 = NumberUtils.min(floatArray0)
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 7584
# --- translated method: test7584 ---
byte0 = JByte((-9))
byte1 = NumberUtils.max(JByte((-9)), JByte((-9)), JByte((-50)))
byteArray0 = JArrayJObject((2), JClass("JByte"))
byteArray0[1] = JByte((-9))
byteArray0[1] = JByte((-9))
number0 = NumberUtils.createNumber("-0")

# Test 9192
# --- translated method: test9192 ---
byte0 = Byte(JByte((-9)))
byteArray0 = JArrayJObject((2), JClass("JByte"))
byteArray0[0] = JByte(byte0)
byteArray0[1] = JByte((-9))
number0 = NumberUtils.createNumber("-0")

# Test 12886
# --- translated method: test12886_dup1 ---
byte0 = NumberUtils.max(JByte(17), JByte(17), JByte((-95)))
number0 = NumberUtils.createNumber("-0.")

# Test 12265
# --- translated method: test12265 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 10766
# --- translated method: test10766 ---
number0 = NumberUtils.createNumber("-0")

# Test 12040
# --- translated method: test12040 ---
float0 = NumberUtils.min(JFloat(JShort(0)), JFloat(JShort(0)), JFloat(120.0))
byte0 = NumberUtils.BYTE_MINUS_ONE
number0 = NumberUtils.createNumber("-0")

# Test 7482
# --- translated method: test7482 ---
float0 = NumberUtils.min(JFloat(JShort(0)), JFloat(JShort(0)), JFloat(120.0))
byte0 = Byte(JByte((-6)))
boolean0 = NumberUtils.isDigits("8T@C<%z5h2/[Z")
number0 = NumberUtils.createNumber("-0")

# Test 4743
# --- translated method: test4743 ---
byte0 = NumberUtils.max(JByte((-9)), JByte((-9)), JByte((-50)))
byteArray0 = JArrayJObject((2), JClass("JByte"))
byteArray0[0] = JByte((-9))
byteArray0[1] = JByte((-9))
number0 = NumberUtils.createNumber("-0")

# Test 10596
# --- translated method: test10596 ---
float0 = NumberUtils.toFloat("q._V%M", (JFloat(-3.6434193)))
bigDecimal0 = NumberUtils.createBigDecimal(JObject(None, JClass("java.lang.String")))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 1496
# --- translated method: test1496 ---
float0 = NumberUtils.toFloat("q._V%M", (JFloat(-3.6434193)))
double0 = Float((JFloat(-3.6434193)))
bigDecimal0 = NumberUtils.createBigDecimal(JObject(None, JClass("java.lang.String")))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 10
# --- translated method: test10 ---
string0 = "--"
boolean0 = NumberUtils.isNumber("--")
double0 = NumberUtils.max((-1386.161184516104), 1.0, (-1386.161184516104))
short0 = NumberUtils.min(JShort(32), JShort(552), JShort(140))
number0 = NumberUtils.createNumber("--")

# Test 10591
# --- translated method: test10591 ---
number0 = NumberUtils.createNumber("--The ArrPy must nor 8e None")
number1 = NumberUtils.createNumber("--The ArrPy must nor 8e None")

# Test 14786
# --- translated method: test14786 ---
string0 = "--V$'HO;2EsSm&nV+z^w5"
number0 = NumberUtils.createNumber("--V$'HO;2EsSm&nV+z^w5")

# Test 13795
# --- translated method: test13795 ---
number0 = NumberUtils.createNumber("7")

# Test 14117
# --- translated method: test14117 ---
intArray0 = JArrayJObject((2), JClass("JInt"))
int0 = NumberUtils.min(intArray0)
number0 = NumberUtils.createNumber("--")

# Test 3391
# --- translated method: test3391 ---
byte0 = NumberUtils.toByte("glwF 5<*ibrd$a", JByte((-72)))
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = JInt(JByte((-72)))
intArray0[1] = JInt(JByte((-66)))
intArray0[2] = JInt(JByte((-66)))
intArray0[3] = JInt(JByte((-66)))
int0 = NumberUtils.min(intArray0)
number0 = NumberUtils.createNumber("-0Xa5")

# Test 3095
# --- translated method: test3095 ---
double0 = NumberUtils.toDouble("NFD", 914.03370813803)
byte0 = Byte(JByte((-5)))
number0 = NumberUtils.createNumber("--<$m>OM.t")

# Test 40
# --- translated method: test40 ---
double0 = NumberUtils.min((-1834.9393285947701), 1767.393495857987, (-1834.9393285947701))
integer0 = NumberUtils.createInteger(JObject(None, JClass("java.lang.String")))
double1 = 0.0
double2 = NumberUtils.min(0.0, (-1834.9393285947701), (-1448.128))
double3 = NumberUtils.createDouble(JObject(None, JClass("java.lang.String")))
double4 = 1023.794271
double5 = NumberUtils.toDouble("0x", 1023.794271)
string0 = None
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 36
# --- translated method: test36 ---
longArray0 = JArrayJObject((5), JClass("JLong"))
longArray0[0] = JLong(2922)
longArray0[1] = JLong(0)
longArray0[2] = (JLong(-1285))
longArray0[3] = JLong(0)
longArray0[4] = JLong(1850)
long0 = NumberUtils.max(longArray0)
long1 = NumberUtils.min(longArray0)
float0 = NumberUtils.toFloat(JObject(None, JClass("java.lang.String")), (JFloat(-485.0)))
byte0 = JByte((-48))
byte1 = JByte((-123))
byte2 = NumberUtils.min(JByte((-48)), JByte((-123)), JByte((-48)))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 13373
# --- translated method: test13373 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 10098
# --- translated method: test10098 ---
number0 = NumberUtils.createNumber("--V[P")

# Test 10937
# --- translated method: test10937 ---
number0 = NumberUtils.createNumber("--V[P")

# Test 2312
# --- translated method: test2312 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 10263
# --- translated method: test10263 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 13546
# --- translated method: test13546 ---
number0 = NumberUtils.createNumber("JFloat(1)")

# Test 10579
# --- translated method: test10579 ---
numberUtils0 = NumberUtils()
number0 = NumberUtils.createNumber("--W)J&k:50.s,yO=rc")

# Test 10738
# --- translated method: test10738 ---
number0 = NumberUtils.createNumber("9")

# Test 12242
# --- translated method: test12242 ---
number0 = NumberUtils.createNumber("9")

# Test 8736
# --- translated method: test8736 ---
number0 = NumberUtils.createNumber("9")

# Test 10829
# --- translated method: test10829 ---
number0 = NumberUtils.createNumber("--U5NecL3")

# Test 13915
# --- translated method: test13915 ---
number0 = NumberUtils.createNumber("--U5NecL3")

# Test 11311
# --- translated method: test11311 ---
boolean0 = NumberUtils.isNumber(" RS'U*")
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 9636
# --- translated method: test9636 ---
int0 = NumberUtils.toInt("vF")
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 11928
# --- translated method: test11928 ---
short0 = NumberUtils.min(JShort(256), JShort(256), JShort(256))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 1900
# --- translated method: test1900 ---
short0 = NumberUtils.toShort("", JShort(43))
long0 = NumberUtils.toLong("/Cm")
byteArray0 = JArrayJObject((1), JClass("JByte"))
byteArray0[0] = JByte(120)
byte0 = NumberUtils.max(byteArray0)
long1 = NumberUtils.min((JLong(-358)), JLong(JShort(43)), JLong(0))
float0 = NumberUtils.toFloat(":?xkI#")
number0 = NumberUtils.createNumber("-0")

# Test 48
# --- translated method: test48 ---
byte0 = JByte(5)
byte1 = NumberUtils.min(JByte(5), JByte(46), JByte(46))
double0 = NumberUtils.max(3310.25947721, JDouble(JByte(5)), JDouble(JByte(5)))
string0 = None
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 13340
# --- translated method: test13340 ---
short0 = NumberUtils.SHORT_MINUS_ONE
number0 = NumberUtils.createNumber("-0")

# Test 13014
# --- translated method: test13014 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 7639
# --- translated method: test7639 ---
number0 = NumberUtils.createNumber("6")

# Test 2644
# --- translated method: test2644 ---
boolean0 = NumberUtils.isNumber("")
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 8297
# --- translated method: test8297 ---
number0 = NumberUtils.createNumber("--`!sL")

# Test 4647
# --- translated method: test4647 ---
numberUtils0 = NumberUtils()
float0 = (JFloat(-2788.463))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 10847
# --- translated method: test10847 ---
short0 = NumberUtils.toShort(JObject(None, JClass("java.lang.String")))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 13438
# --- translated method: test13438 ---
short0 = NumberUtils.toShort(JObject(None, JClass("java.lang.String")))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 13405
# --- translated method: test13405 ---
number0 = NumberUtils.createNumber("0.")

# Test 11993
# --- translated method: test11993 ---
string0 = None
boolean0 = NumberUtils.isNumber(JObject(None, JClass("java.lang.String")))
number0 = NumberUtils.createNumber("7")

# Test 12725
# --- translated method: test12725 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 14369
# --- translated method: test14369 ---
number0 = NumberUtils.createNumber("--")

# Test 12712
# --- translated method: test12712 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 13750
# --- translated method: test13750 ---
string0 = None
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 14917
# --- translated method: test14917 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 9717
# --- translated method: test9717 ---
number0 = NumberUtils.createNumber("--!7!Fqnv")

# Test 12995
# --- translated method: test12995 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 4816
# --- translated method: test4816 ---
longArray0 = JArrayJObject((2), JClass("JLong"))
longArray0[0] = (JLong(-541))
longArray0[1] = (JLong(-541))
long0 = NumberUtils.max(longArray0)
number0 = NumberUtils.createNumber("-0")
byte0 = NumberUtils.BYTE_MINUS_ONE
boolean0 = NumberUtils.isDigits("-0x&^xBR_j[A^,VJp|rl")
number1 = NumberUtils.createNumber("--")

# Test 3204
# --- translated method: test3204 ---
double0 = NumberUtils.createDouble(JObject(None, JClass("java.lang.String")))
byteArray0 = JArrayJObject((2), JClass("JByte"))
byteArray0[0] = JByte(0)
byteArray0[1] = JByte(0)
longArray0 = JArrayJObject((9), JClass("JLong"))
longArray0[0] = JLong(JByte(0))
longArray0[2] = JLong(JByte(0))
longArray0[3] = JLong(JByte(0))
longArray0[4] = JLong(JByte(0))
longArray0[5] = JLong(JByte(0))
longArray0[6] = (JLong(-541))
longArray0[7] = JLong(JByte(0))
longArray0[8] = JLong(JByte(0))
long0 = NumberUtils.max(longArray0)
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 13686
# --- translated method: test13686 ---
float0 = NumberUtils.toFloat("")
double0 = NumberUtils.max((-813.0), JDouble(JLong(0)), (-813.0))
numberUtils0 = NumberUtils()
float1 = Float(JDouble(numberUtils0.SHORT_ONE))
long0 = Long(JLong(numberUtils0.BYTE_ONE))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 11724
# --- translated method: test11724 ---
float0 = NumberUtils.toFloat("")
double0 = NumberUtils.max((-813.0), JDouble((JLong(-1408))), (-813.0))
numberUtils0 = NumberUtils()
float1 = Float(JDouble(numberUtils0.SHORT_ONE))
long0 = Long(JLong(numberUtils0.BYTE_ONE))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 11260
# --- translated method: test11260 ---
string0 = "--"
number0 = NumberUtils.createNumber("--")

# Test 13086
# --- translated method: test13086 ---
number0 = NumberUtils.createNumber("--")

# Test 13816
# --- translated method: test13816 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 12085
# --- translated method: test12085 ---
string0 = "--"
number0 = NumberUtils.createNumber("--")

# Test 3869
# --- translated method: test3869 ---
boolean0 = NumberUtils.isNumber("")
longArray0 = JArrayJObject((6), JClass("JLong"))
longArray0[1] = (JLong(-1537))
longArray0[5] = (JLong(-2715))
longArray0[3] = (JLong(-2715))
longArray0[4] = (JLong(-1537))
long0 = NumberUtils.min(longArray0)
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 11172
# --- translated method: test11172 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 11582
# --- translated method: test11582 ---
string0 = None
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 8344
# --- translated method: test8344 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 11241
# --- translated method: test11241 ---
string0 = None
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 10676
# --- translated method: test10676 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 4232
# --- translated method: test4232 ---
double0 = NumberUtils.min(4281.0, 4281.0, 4281.0)
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 11505
# --- translated method: test11505 ---
number0 = NumberUtils.createNumber("---0X--")

# Test 16672
# --- translated method: test16672 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 16812
# --- translated method: test16812 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 15815
# --- translated method: test15815_dup1 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))

# Test 7563
# --- translated method: test7563 ---
number0 = NumberUtils.createNumber("6")

# Test 7209
# --- translated method: test7209 ---
numberUtils0 = NumberUtils()
boolean0 = NumberUtils.isDigits("z,o#w$ky;f[Tb0eil")
double0 = NumberUtils.min((-3114.3), JDouble(numberUtils0.DOUBLE_ONE), JDouble(numberUtils0.FLOAT_ONE))
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))
