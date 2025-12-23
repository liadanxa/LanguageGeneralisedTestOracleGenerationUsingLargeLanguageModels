# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_7\FailingTests.java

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

# Test 25514
# --- translated method: test25514 ---
# Declared exception: java.lang.NumberFormatException
# U7`]7FirVpD is not a valid number.
NumberUtils.createNumber("U7`]7FirVpD")
} catch(Throwable t) {
verifyOracleException(t)

# Test 23403
# --- translated method: test23403 ---
# Declared exception: java.lang.NumberFormatException
# 'f is not a valid number.
NumberUtils.createNumber("'f")
} catch(Throwable t) {
verifyOracleException(t)

# Test 19897
# --- translated method: test19897 ---
# Declared exception: java.lang.NumberFormatException
# >,6nI8&yr#CsYpA]F is not a valid number.
NumberUtils.createNumber(">,6nI8&yr#CsYpA]F")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25237
# --- translated method: test25237 ---
# Declared exception: java.lang.NumberFormatException
# Array cannot be empty. is not a valid number.
NumberUtils.createNumber("Array cannot be empty.")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25006
# --- translated method: test25006 ---
# Declared exception: java.lang.NumberFormatException
# 0De.ects4J_BugReport_Violation] is not a valid number.
NumberUtils.createNumber("0De.ects4J_BugReport_Violation]")
} catch(Throwable t) {
verifyOracleException(t)

# Test 21730
# --- translated method: test21730 ---
# Declared exception: java.lang.NumberFormatException
# defects4j.instrumentation.enabled is not a valid number.
NumberUtils.createNumber("defects4j.instrumentation.enabled")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25667
# --- translated method: test25667 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
NumberUtils.createNumber("---0x(?: s|[s&&g^ ]])s*")

# Test 24567
# --- translated method: test24567 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"-sZ\"
NumberUtils.createNumber("-0XsZ")
} catch(Throwable t) {
verifyOracleException(t)

# Test 19850
# --- translated method: test19850 ---
string0 = None
integer0 = NumberUtils.createInteger(JObject(None, JClass("java.lang.String")))
# Declared exception: java.lang.NumberFormatException
# For input string: \"{1b]w0gqsvkfwRL\"
NumberUtils.createNumber("0X{1b]w0gqsvkfwRL")
} catch(Throwable t) {
verifyOracleException(t)

# Test 16909
# --- translated method: test16909 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"-B*AKeRm8\"
NumberUtils.createNumber("-0xB*AKeRm8")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25749
# --- translated method: test25749 ---
# Declared exception: java.lang.NumberFormatException
# }4ICYLx?<^i'w,s is not a valid number.
NumberUtils.createNumber_orig("}4ICYLx?<^i'w,s")
} catch(Throwable t) {
verifyOracleException(t)

# Test 16909
# --- translated method: test16909 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"-B*AKeRm8\"
NumberUtils.createNumber("-0xB*AKeRm8")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25706
# --- translated method: test25706 ---
# Declared exception: java.lang.NumberFormatException
# -e-0x(w s|[?&&g^ ]])s* is not a valid number.
NumberUtils.createNumber("-e-0x(w s|[?&&g^ ]])s*")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25356
# --- translated method: test25356 ---
# Declared exception: java.lang.NumberFormatException
# >,enI8&yr#CsYpC]F is not a valid number.
NumberUtils.createNumber(">,enI8&yr#CsYpC]F")
} catch(Throwable t) {
verifyOracleException(t)

# Test 20415
# --- translated method: test20415 ---
# Declared exception: java.lang.NumberFormatException
# ef is not a valid number.
NumberUtils.createNumber("ef")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25734
# --- translated method: test25734 ---
# Declared exception: java.lang.NumberFormatException
# Strings must not benull is not a valid number.
NumberUtils.createNumber("Strings must not benull")
} catch(Throwable t) {
verifyOracleException(t)

# Test 23693
# --- translated method: test23693 ---
# Declared exception: java.lang.NumberFormatException
# 0C6tOC{.RkE@bN:Np is not a valid number.
NumberUtils.createNumber("0C6tOC{.RkE@bN:Np")
} catch(Throwable t) {
verifyOracleException(t)

# Test 22828
# --- translated method: test22828 ---
# Declared exception: java.lang.NumberFormatException
# [D is not a valid number.
NumberUtils.createNumber_orig("[D")
} catch(Throwable t) {
verifyOracleException(t)

# Test 23762
# --- translated method: test23762 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("!-S!ei]79")
} catch(Throwable t) {
verifyOracleException(t)

# Test 23077
# --- translated method: test23077 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber_orig("- uy!ztWnE7bfA89")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25721
# --- translated method: test25721 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber_orig("zX+'6ew9")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25645
# --- translated method: test25645 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("- uy!ztWnE7bfA89")
} catch(Throwable t) {
verifyOracleException(t)

# Test 24699
# --- translated method: test24699 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("Minimum abbreviation width is 4")
} catch(Throwable t) {
verifyOracleException(t)

# Test 23490
# --- translated method: test23490 ---
# Declared exception: java.lang.NumberFormatException
# /- is not a valid number.
NumberUtils.createNumber("/-")
} catch(Throwable t) {
verifyOracleException(t)

# Test 24192
# --- translated method: test24192 ---
# Declared exception: java.lang.NumberFormatException
# Aborting to protect against StackOverflowError - output of one loop is the input of another is not a valid number.
NumberUtils.createNumber("Aborting to protect against StackOverflowError - output of one loop is the input of another")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25300
# --- translated method: test25300 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("X5!,2.A~e8")
} catch(Throwable t) {
verifyOracleException(t)

# Test 10288
# --- translated method: test10288 ---
float0 = NumberUtils.toFloat("94")
number0 = NumberUtils.createNumber("94")
byte0 = NumberUtils.toByte("94")
# Declared exception: java.lang.NumberFormatException
# org.apache.commons.lang3.math.NumberUtils is not a valid number.
NumberUtils.createNumber("org.apache.commons.lang3.math.NumberUtils")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15835
# --- translated method: test15835 ---
# Declared exception: java.lang.NumberFormatException
# +q.44h!&\"<eD:dk: is not a valid number.
NumberUtils.createNumber("+q.44h!&\"<eD:dk:")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25238
# --- translated method: test25238 ---
string0 = "%0xThe Array must not be nuYl"
# Declared exception: java.lang.NumberFormatException
# %0xThe Array must not be nuYl is not a valid number.
NumberUtils.createNumber("%0xThe Array must not be nuYl")
} catch(Throwable t) {
verifyOracleException(t)

# Test 21710
# --- translated method: test21710 ---
# Declared exception: java.lang.NumberFormatException
# EEE8$j5hQGuXX>; is not a valid number.
NumberUtils.createNumber("EEE8$j5hQGuXX>;")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25720
# --- translated method: test25720 ---
# Declared exception: java.lang.NumberFormatException
# [D is not a valid number.
NumberUtils.createNumber("[D")
} catch(Throwable t) {
verifyOracleException(t)

# Test 22959
# --- translated method: test22959 ---
# Declared exception: java.lang.NumberFormatException
# Illegal embedded sign character
NumberUtils.createNumber("/-=1")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25735
# --- translated method: test25735 ---
# Declared exception: java.lang.NumberFormatException
# .NzOE%d is not a valid number.
NumberUtils.createNumber(".NzOE%d")
} catch(Throwable t) {
verifyOracleException(t)

# Test 21315
# --- translated method: test21315 ---
string0 = "/-=1"
# Declared exception: java.lang.NumberFormatException
# Illegal embedded sign character
NumberUtils.createNumber_orig("/-=1")
} catch(Throwable t) {
verifyOracleException(t)

# Test 7667
# --- translated method: test7667 ---
long0 = (JLong(-37))
long1 = NumberUtils.max(JLong(1055), (JLong(-5522)), (JLong(-37)))
string0 = ".T-Z_0Q3'BT}bl"
# Declared exception: java.lang.NumberFormatException
# For input string: \"T|#2bR^\"
NumberUtils.createNumber("T|#2bR^PF HP\"*v6")
} catch(Throwable t) {
verifyOracleException(t)

# Test 21173
# --- translated method: test21173 ---
# Declared exception: java.lang.NumberFormatException
# X!.Ae is not a valid number.
NumberUtils.createNumber("X!.Ae")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25566
# --- translated method: test25566 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("...")
} catch(Throwable t) {
verifyOracleException(t)

# Test 19569
# --- translated method: test19569 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("-.?..")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25424
# --- translated method: test25424 ---
# Declared exception: java.lang.NumberFormatException
# \"7>]7FirVpD is not a valid number.
NumberUtils.createNumber("\"7>]7FirVpD")
} catch(Throwable t) {
verifyOracleException(t)

# Test 20136
# --- translated method: test20136 ---
# Declared exception: java.lang.NumberFormatException
# D is not a valid number.
NumberUtils.createNumber("D")
} catch(Throwable t) {
verifyOracleException(t)

# Test 5436
# --- translated method: test5436 ---
string0 = "jsBx'HXZqe"
# Declared exception: java.lang.NumberFormatException
# jsBx'HXZqe is not a valid number.
NumberUtils.createNumber("jsBx'HXZqe")
} catch(Throwable t) {
verifyOracleException(t)

# Test 5029
# --- translated method: test5029 ---
number0 = NumberUtils.createNumber_orig("--")
# Undeclared exception: java.lang.NumberFormatException
# For input string: \"--\"
NumberUtils.createDouble("--")
} catch(Throwable t) {
verifyOracleException(t)

# Test 5006
# --- translated method: test5006 ---
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))
string0 = "X5!,2.A~e8"
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber_orig("X5!,2.A~e8")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3961
# --- translated method: test3961 ---
byte0 = Byte(JByte(74))
int0 = NumberUtils.toInt("jF{G<wWlELnZ8G}9", JInt(JByte(74)))
int1 = NumberUtils.toInt("jF{G<wWlELnZ8G}9")
byte1 = Byte(JByte(48))
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("jF{G<wWlELnZ8G}9")
} catch(Throwable t) {
verifyOracleException(t)

# Test 6752
# --- translated method: test6752 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("B*AKeRm8")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3402
# --- translated method: test3402 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber_orig("...")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2984
# --- translated method: test2984 ---
float0 = NumberUtils.toFloat("w;~o!/")
# Declared exception: java.lang.NumberFormatException
# For input string: \"-\"
NumberUtils.createNumber("-0x")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2539
# --- translated method: test2539 ---
float0 = NumberUtils.toFloat("94")
float1 = NumberUtils.max((JFloat(-2383.0)), JFloat(362.5), JFloat(1162.66))
boolean0 = NumberUtils.isNumber("94")
numberUtils0 = NumberUtils()
# Declared exception: java.lang.NumberFormatException
# Illegal embedded sign character
NumberUtils.createNumber_orig("/-=7")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2487
# --- translated method: test2487 ---
short0 = NumberUtils.min(JShort(527), JShort(527), JShort(2375))
float0 = NumberUtils.max(JFloat(3023), JFloat(3023), JFloat(JLong(47)))
byte0 = NumberUtils.toByte("qh*g]#CMK1>p@S1\":", JByte(10))
# Declared exception: java.lang.NumberFormatException
# U7}vvkFpD is not a valid number.
NumberUtils.createNumber_orig("U7}vvkFpD")

# Test 23762
# --- translated method: test23762 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("!-S!ei]79")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25645
# --- translated method: test25645 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("- uy!ztWnE7bfA89")
} catch(Throwable t) {
verifyOracleException(t)

# Test 24699
# --- translated method: test24699 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("Minimum abbreviation width is 4")
} catch(Throwable t) {
verifyOracleException(t)

# Test 23490
# --- translated method: test23490 ---
# Declared exception: java.lang.NumberFormatException
# /- is not a valid number.
NumberUtils.createNumber("/-")
} catch(Throwable t) {
verifyOracleException(t)

# Test 24192
# --- translated method: test24192 ---
# Declared exception: java.lang.NumberFormatException
# Aborting to protect against StackOverflowError - output of one loop is the input of another is not a valid number.
NumberUtils.createNumber("Aborting to protect against StackOverflowError - output of one loop is the input of another")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25300
# --- translated method: test25300 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("X5!,2.A~e8")
} catch(Throwable t) {
verifyOracleException(t)

# Test 10288
# --- translated method: test10288 ---
float0 = NumberUtils.toFloat("94")
number0 = NumberUtils.createNumber("94")
byte0 = NumberUtils.toByte("94")
# Declared exception: java.lang.NumberFormatException
# org.apache.commons.lang3.math.NumberUtils is not a valid number.
NumberUtils.createNumber("org.apache.commons.lang3.math.NumberUtils")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15835
# --- translated method: test15835 ---
# Declared exception: java.lang.NumberFormatException
# +q.44h!&\"<eD:dk: is not a valid number.
NumberUtils.createNumber("+q.44h!&\"<eD:dk:")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25238
# --- translated method: test25238 ---
string0 = "%0xThe Array must not be nuYl"
# Declared exception: java.lang.NumberFormatException
# %0xThe Array must not be nuYl is not a valid number.
NumberUtils.createNumber("%0xThe Array must not be nuYl")
} catch(Throwable t) {
verifyOracleException(t)

# Test 21710
# --- translated method: test21710 ---
# Declared exception: java.lang.NumberFormatException
# EEE8$j5hQGuXX>; is not a valid number.
NumberUtils.createNumber("EEE8$j5hQGuXX>;")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25720
# --- translated method: test25720 ---
# Declared exception: java.lang.NumberFormatException
# [D is not a valid number.
NumberUtils.createNumber("[D")
} catch(Throwable t) {
verifyOracleException(t)

# Test 22959
# --- translated method: test22959 ---
# Declared exception: java.lang.NumberFormatException
# Illegal embedded sign character
NumberUtils.createNumber("/-=1")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25735
# --- translated method: test25735 ---
# Declared exception: java.lang.NumberFormatException
# .NzOE%d is not a valid number.
NumberUtils.createNumber(".NzOE%d")
} catch(Throwable t) {
verifyOracleException(t)

# Test 7667
# --- translated method: test7667 ---
long0 = (JLong(-37))
long1 = NumberUtils.max(JLong(1055), (JLong(-5522)), (JLong(-37)))
string0 = ".T-Z_0Q3'BT}bl"
# Declared exception: java.lang.NumberFormatException
# For input string: \"T|#2bR^\"
NumberUtils.createNumber("T|#2bR^PF HP\"*v6")

# Test 21173
# --- translated method: test21173 ---
# Declared exception: java.lang.NumberFormatException
# X!.Ae is not a valid number.
NumberUtils.createNumber("X!.Ae")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25566
# --- translated method: test25566 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("...")
} catch(Throwable t) {
verifyOracleException(t)

# Test 19569
# --- translated method: test19569 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("-.?..")
} catch(Throwable t) {
verifyOracleException(t)

# Test 25424
# --- translated method: test25424 ---
# Declared exception: java.lang.NumberFormatException
# \"7>]7FirVpD is not a valid number.
NumberUtils.createNumber("\"7>]7FirVpD")
} catch(Throwable t) {
verifyOracleException(t)

# Test 20136
# --- translated method: test20136 ---
# Declared exception: java.lang.NumberFormatException
# D is not a valid number.
NumberUtils.createNumber("D")
} catch(Throwable t) {
verifyOracleException(t)

# Test 5436
# --- translated method: test5436 ---
string0 = "jsBx'HXZqe"
# Declared exception: java.lang.NumberFormatException
# jsBx'HXZqe is not a valid number.
NumberUtils.createNumber("jsBx'HXZqe")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3961
# --- translated method: test3961 ---
byte0 = Byte(JByte(74))
int0 = NumberUtils.toInt("jF{G<wWlELnZ8G}9", JInt(JByte(74)))
int1 = NumberUtils.toInt("jF{G<wWlELnZ8G}9")
byte1 = Byte(JByte(48))
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("jF{G<wWlELnZ8G}9")
} catch(Throwable t) {
verifyOracleException(t)

# Test 6752
# --- translated method: test6752 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("B*AKeRm8")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2984
# --- translated method: test2984 ---
float0 = NumberUtils.toFloat("w;~o!/")
# Declared exception: java.lang.NumberFormatException
# For input string: \"-\"
NumberUtils.createNumber("-0x")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2038
# --- translated method: test2038 ---
boolean0 = NumberUtils.isDigits("<F")
int0 = Integer((-709))
integer0 = Integer((-709))
# Declared exception: java.lang.NumberFormatException
# <F is not a valid number.
NumberUtils.createNumber("<F")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1778
# --- translated method: test1778 ---
boolean0 = NumberUtils.isDigits("!8wSV=(GLMW^")
boolean1 = NumberUtils.isDigits("!8wSV=(GLMW^")
long0 = JLong(925)
long1 = NumberUtils.max(JLong(925), JLong(925), JLong(925))
byte0 = JByte(61)
byte1 = Byte(JByte(61))
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[2] = JDouble(JByte(byte1))
double0 = NumberUtils.min(doubleArray0)
# Declared exception: java.lang.NumberFormatException
# For input string: \"\"
NumberUtils.createNumber("0x")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1588
# --- translated method: test1588 ---
boolean0 = NumberUtils.isDigits("!8wSV=(GLMW^")
boolean1 = NumberUtils.isDigits("!8wSV=(GLMW^")
long0 = NumberUtils.max(JLong(925), JLong(925), JLong(925))
byte0 = Byte(JByte(61))
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = JDouble(JByte(byte0))
doubleArray0[1] = JDouble(JByte(byte0))
doubleArray0[2] = JDouble(JByte(byte0))
float0 = NumberUtils.toFloat("!8wSV=(GLMW^")
# Declared exception: java.lang.NumberFormatException
# For input string: \"-.K?cKsFFA_`+\"
NumberUtils.createNumber("-0X.K?cKsFFA_`+")
} catch(Throwable t) {
verifyOracleException(t)

# Test 5204
# --- translated method: test5204 ---
# Declared exception: java.lang.NumberFormatException
# Illegal embedded sign character
NumberUtils.createNumber(" 2~y;:]+:[F^u6n-U7")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1261
# --- translated method: test1261 ---
float0 = NumberUtils.toFloat("94")
number0 = NumberUtils.createNumber(JObject(None, JClass("java.lang.String")))
# Declared exception: java.lang.NumberFormatException
# For input string: \"!A]FN&!/;\"
NumberUtils.createNumber("0X!A]FN&!/;")
} catch(Throwable t) {
verifyOracleException(t)

# Test 559
# --- translated method: test559 ---
longArray0 = JArrayJObject((7), JClass("JLong"))
longArray0[0] = JLong(1660)
float0 = NumberUtils.toFloat("S?6cY16YXZ")
# Declared exception: java.lang.NumberFormatException
# !A]FN&!/; is not a valid number.
NumberUtils.createNumber("!A]FN&!/;")
} catch(Throwable t) {
verifyOracleException(t)

# Test 291
# --- translated method: test291 ---
byte0 = NumberUtils.max(JByte(1), JByte((-113)), JByte((-113)))
float0 = NumberUtils.toFloat(JObject(None, JClass("java.lang.String")))
# Declared exception: java.lang.NumberFormatException
# org.apache.commons.lang3.StringUtils is not a valid number.
NumberUtils.createNumber("org.apache.commons.lang3.StringUtils")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3078
# --- translated method: test3078 ---
# Declared exception: java.lang.NumberFormatException
# Strings must not be null is not a valid number.
NumberUtils.createNumber("Strings must not be None")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3596
# --- translated method: test3596 ---
# Declared exception: java.lang.NumberFormatException
# org.apache.co9mons.lang3.StringUtils is not a valid number.
NumberUtils.createNumber("org.apache.co9mons.lang3.StringUtils")
} catch(Throwable t) {
verifyOracleException(t)

# Test 212
# --- translated method: test212 ---
boolean0 = NumberUtils.isDigits(")q")
int0 = NumberUtils.toInt(")q")
int1 = 2385
int2 = 2905
int3 = NumberUtils.min((-709), 2385, 2905)
# Declared exception: java.lang.NumberFormatException
# .K?cKsFFA_`+ is not a valid number.
NumberUtils.createNumber(".K?cKsFFA_`+")
} catch(Throwable t) {
verifyOracleException(t)

# Test 132
# --- translated method: test132 ---
boolean0 = NumberUtils.isDigits("!8wSV=(GLMW^")
boolean1 = NumberUtils.isDigits("!8wSV=(GLMW^")
long0 = JLong(925)
long1 = JLong(925)
long2 = NumberUtils.max(JLong(925), JLong(925), JLong(925))
byte0 = NumberUtils.toByte("!8wSV=(GLMW^", JByte(61))
doubleArray0 = JArrayJObject((3), JClass("JDouble"))
doubleArray0[0] = JDouble(JLong(925))
doubleArray0[1] = JDouble(JByte(61))
doubleArray0[2] = JDouble(JByte(61))
double0 = NumberUtils.min(doubleArray0)
# Declared exception: java.lang.NumberFormatException
# For input string: \"\"
NumberUtils.createNumber("0x")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3199
# --- translated method: test3199 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"-\"
NumberUtils.createNumber("-0X")
} catch(Throwable t) {
verifyOracleException(t)

# Test 24
# --- translated method: test24 ---
float0 = NumberUtils.toFloat("--")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
NumberUtils.createNumber("--")

# Test 3388
# --- translated method: test3388 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
NumberUtils.createNumber("---0x(?: s|[s&&[^ ]])s*")

# Test 19576
# --- translated method: test19576 ---
# Declared exception: java.lang.NumberFormatException
# Fh+ZbF is not a valid number.
NumberUtils.createNumber("Fh+ZbF")
} catch(Throwable t) {
verifyOracleException(t)

# Test 18036
# --- translated method: test18036 ---
string0 = ")F"
# Declared exception: java.lang.NumberFormatException
# )F is not a valid number.
NumberUtils.createNumber(")F")
} catch(Throwable t) {
verifyOracleException(t)

# Test 17346
# --- translated method: test17346 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("8Je7")
} catch(Throwable t) {
verifyOracleException(t)

# Test 20459
# --- translated method: test20459 ---
# Declared exception: java.lang.NumberFormatException
# oJJ4o\"KYZ>4=`9=ER3D is not a valid number.
NumberUtils.createNumber("oJJ4o\"KYZ>4=`9=ER3D")
} catch(Throwable t) {
verifyOracleException(t)

# Test 21377
# --- translated method: test21377 ---
# Declared exception: java.lang.NumberFormatException
# FI[V.9K6w9K?8\"(J.Ew is not a valid number.
NumberUtils.createNumber("FI[V.9K6w9K?8\"(J.Ew")
} catch(Throwable t) {
verifyOracleException(t)

# Test 18822
# --- translated method: test18822 ---
# Declared exception: java.lang.NumberFormatException
# is not a valid number. is not a valid number.
NumberUtils.createNumber(" is not a valid number.")
} catch(Throwable t) {
verifyOracleException(t)

# Test 17876
# --- translated method: test17876 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"-0At,<ld8\"
NumberUtils.createNumber("-0X0At,<ld8")
} catch(Throwable t) {
verifyOracleException(t)

# Test 17739
# --- translated method: test17739 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \".BOq>\"
NumberUtils.createNumber("0X.BOq>")
} catch(Throwable t) {
verifyOracleException(t)

# Test 13853
# --- translated method: test13853 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"-J|1\"
NumberUtils.createNumber("-0xJ|1")
} catch(Throwable t) {
verifyOracleException(t)

# Test 16479
# --- translated method: test16479 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"-0Atd,<ld8\"
NumberUtils.createNumber("-0X0Atd,<ld8")
} catch(Throwable t) {
verifyOracleException(t)

# Test 18625
# --- translated method: test18625 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"->At,<ld8\"
NumberUtils.createNumber("-0X>At,<ld8")
} catch(Throwable t) {
verifyOracleException(t)

# Test 21167
# --- translated method: test21167 ---
# Declared exception: java.lang.NumberFormatException
# E* is not a valid number.
NumberUtils.createNumber("E*")
} catch(Throwable t) {
verifyOracleException(t)

# Test 20368
# --- translated method: test20368 ---
# Declared exception: java.lang.NumberFormatException
# -3x/=EFVu~5zc\"-)ez is not a valid number.
NumberUtils.createNumber("-3x/=EFVu~5zc\"-)ez")
} catch(Throwable t) {
verifyOracleException(t)

# Test 21312
# --- translated method: test21312 ---
# Declared exception: java.lang.NumberFormatException
# Fh+,bj|F is not a valid number.
NumberUtils.createNumber("Fh+,bj|F")
} catch(Throwable t) {
verifyOracleException(t)

# Test 21666
# --- translated method: test21666 ---
# Declared exception: java.lang.NumberFormatException
# VacEu? is not a valid number.
NumberUtils.createNumber("VacEu?")
} catch(Throwable t) {
verifyOracleException(t)

# Test 21260
# --- translated method: test21260 ---
# Declared exception: java.lang.NumberFormatException
# '0<\"4#2eVPj+ is not a valid number.
NumberUtils.createNumber("'0<\"4#2eVPj+")
} catch(Throwable t) {
verifyOracleException(t)

# Test 20109
# --- translated method: test20109 ---
# Declared exception: java.lang.NumberFormatException
# '08<\"4#2eVPj+ is not a valid number.
NumberUtils.createNumber("'08<\"4#2eVPj+")
} catch(Throwable t) {
verifyOracleException(t)

# Test 18807
# --- translated method: test18807 ---
# Declared exception: java.lang.NumberFormatException
# KLV~Ya`=9iSE-Ef is not a valid number.
NumberUtils.createNumber("KLV~Ya`=9iSE-Ef")
} catch(Throwable t) {
verifyOracleException(t)

# Test 19735
# --- translated method: test19735 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("2EOt5r`Ju^=3")
} catch(Throwable t) {
verifyOracleException(t)

# Test 20095
# --- translated method: test20095 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber(".")
} catch(Throwable t) {
verifyOracleException(t)

# Test 21672
# --- translated method: test21672 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("i%EOt5rJ1^=3")
} catch(Throwable t) {
verifyOracleException(t)

# Test 21170
# --- translated method: test21170 ---
string0 = "0-wO-G4X~\\Ov,>*"
# Declared exception: java.lang.NumberFormatException
# 0-wO-G4X~Ov,>* is not a valid number.
NumberUtils.createNumber("0-wO-G4X~Ov,>*")
} catch(Throwable t) {
verifyOracleException(t)

# Test 20025
# --- translated method: test20025 ---
# Declared exception: java.lang.NumberFormatException
# org.apache.commons.lang3.StringUtils is not a valid number.
NumberUtils.createNumber("org.apache.commons.lang3.StringUtils")
} catch(Throwable t) {
verifyOracleException(t)

# Test 17575
# --- translated method: test17575 ---
# Declared exception: java.lang.NumberFormatException
# FI/V.36w!?8\"(J:Ew is not a valid number.
NumberUtils.createNumber("FI/V.36w!?8\"(J:Ew")
} catch(Throwable t) {
verifyOracleException(t)

# Test 14770
# --- translated method: test14770 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"((8\"
NumberUtils.createNumber("-0((8")
} catch(Throwable t) {
verifyOracleException(t)

# Test 16596
# --- translated method: test16596 ---
# Declared exception: java.lang.NumberFormatException
# -l is not a valid number.
NumberUtils.createNumber("-l")
} catch(Throwable t) {
verifyOracleException(t)

# Test 19470
# --- translated method: test19470 ---
# Declared exception: java.lang.NumberFormatException
# E*1%TLg`a<Qu\"Q is not a valid number.
NumberUtils.createNumber("E*1%TLg`a<Qu\"Q")
} catch(Throwable t) {
verifyOracleException(t)

# Test 21086
# --- translated method: test21086 ---
# Declared exception: java.lang.NumberFormatException
# .- is not a valid number.
NumberUtils.createNumber(".-")
} catch(Throwable t) {
verifyOracleException(t)

# Test 21350
# --- translated method: test21350 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
NumberUtils.createNumber("--")

# Test 17219
# --- translated method: test17219 ---
# Declared exception: java.lang.NumberFormatException
# oJKJ4o\"YZ>4=`9=E3D is not a valid number.
NumberUtils.createNumber("oJKJ4o\"YZ>4=`9=E3D")
} catch(Throwable t) {
verifyOracleException(t)

# Test 19330
# --- translated method: test19330 ---
boolean0 = NumberUtils.isNumber("0X'")
# Declared exception: java.lang.NumberFormatException
# 10.rJIllUSN is not a valid number.
NumberUtils.createNumber("10.rJIllUSN")
} catch(Throwable t) {
verifyOracleException(t)

# Test 17359
# --- translated method: test17359 ---
# Declared exception: java.lang.NumberFormatException
# -x/=EFVu~zc\"-)ez is not a valid number.
NumberUtils.createNumber("-x/=EFVu~zc\"-)ez")
} catch(Throwable t) {
verifyOracleException(t)

# Test 5295
# --- translated method: test5295 ---
string0 = "Minimum abbreviation width is 4"
int0 = NumberUtils.min(100, 100, 70)
short0 = Short(JShort((-493)))
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("Minimum abbreviation width is 4")
} catch(Throwable t) {
verifyOracleException(t)

# Test 4538
# --- translated method: test4538 ---
string0 = "FI[V.3K6w9K?8\"(JYEw"
# Declared exception: java.lang.NumberFormatException
# FI[V.3K6w9K?8\"(JYEw is not a valid number.
NumberUtils.createNumber("FI[V.3K6w9K?8\"(JYEw")
} catch(Throwable t) {
verifyOracleException(t)

# Test 10288
# --- translated method: test10288_dup1 ---
# Declared exception: java.lang.NumberFormatException
# FI[V.3K6w9K?8\"(JYEw is not a valid number.
NumberUtils.createNumber("FI[V.3K6w9K?8\"(JYEw")
} catch(Throwable t) {
verifyOracleException(t)

# Test 4189
# --- translated method: test4189 ---
short0 = NumberUtils.toShort("Aborting to protect against StackOverflowErro - output o one loop is Fhe input of another", JShort((-646)))
int0 = NumberUtils.min(JInt(JShort((-646))), JInt(JShort((-646))), (-181304087))
# Declared exception: java.lang.NumberFormatException
# For input string: \"(8mU8<ACuqZVZ[quc\"
NumberUtils.createNumber("0X(8mU8<ACuqZVZ[quc")
} catch(Throwable t) {
verifyOracleException(t)

# Test 4082
# --- translated method: test4082 ---
byteArray0 = JArrayJObject((4), JClass("JByte"))
byteArray0[0] = JByte((-1))
byte0 = NumberUtils.max(byteArray0)
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("...")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2558
# --- translated method: test2558 ---
string0 = "sG=2a$k'V\\7\\*pd{9"
boolean0 = NumberUtils.isNumber("sG=2a$k'V\u0007*pd{9")
int0 = 2
int1 = NumberUtils.min(2, (-840), 2)
boolean1 = NumberUtils.isNumber("`i@1KN0WR7 2C=!I(")
int2 = (-2709)
int3 = NumberUtils.min((-2709), (-840), 2)
# Declared exception: java.lang.NumberFormatException
# is not a valid number. is not a valid number.
NumberUtils.createNumber_orig(" is not a valid number.")
} catch(Throwable t) {
verifyOracleException(t)

# Test 10902
# --- translated method: test10902 ---
# Declared exception: java.lang.NumberFormatException
# Z)F>L#I*e<hs:Vhf is not a valid number.
NumberUtils.createNumber("Z)F>L#I*e<hs:Vhf")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2297
# --- translated method: test2297 ---
int0 = NumberUtils.min((-264438319), (-264438319), 51)
string0 = "`i@1KN0WR7 2C=!I("
boolean0 = NumberUtils.isNumber("`i@1KN0WR7 2C=!I(")
byte0 = JByte(65)
byte1 = JByte(43)
byte2 = NumberUtils.min(JByte(8), JByte(65), JByte(43))
int1 = NumberUtils.min(1026, (-2709), JInt(JByte(43)))
intArray0 = JArrayJObject((2), JClass("JInt"))
intArray0[0] = (-2709)
intArray0[1] = 51
int2 = NumberUtils.min(intArray0)
# Declared exception: java.lang.NumberFormatException
# For input string: \"(u=k&3K`2GM[T$L\"
NumberUtils.createNumber_orig("0X(u=k&3K`2GM[T$L")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2239
# --- translated method: test2239 ---
int0 = NumberUtils.min((-264438319), (-264438319), 51)
int1 = (-1572)
int2 = NumberUtils.min(51, (-1572), (-2189))
short0 = JShort(0)
short1 = NumberUtils.toShort("-0xi;wxXaw?", JShort(0))
# Declared exception: java.lang.NumberFormatException
# Array cannot be empty. is not a valid number.
NumberUtils.createNumber("Array cannot be empty.")
} catch(Throwable t) {
verifyOracleException(t)

# Test 6626
# --- translated method: test6626 ---
# Declared exception: java.lang.NumberFormatException
# eDAsYo~hoHD=}>).U-ix is not a valid number.
NumberUtils.createNumber_orig("eDAsYo~hoHD=}>).U-ix")
} catch(Throwable t) {
verifyOracleException(t)

# Test 10902
# --- translated method: test10902 ---
# Declared exception: java.lang.NumberFormatException
# Z)F>L#I*e<hs:Vhf is not a valid number.
NumberUtils.createNumber("Z)F>L#I*e<hs:Vhf")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2239
# --- translated method: test2239 ---
int0 = NumberUtils.min((-264438319), (-264438319), 51)
int1 = (-1572)
int2 = NumberUtils.min(51, (-1572), (-2189))
short0 = JShort(0)
short1 = NumberUtils.toShort("-0xi;wxXaw?", JShort(0))
# Declared exception: java.lang.NumberFormatException
# Array cannot be empty. is not a valid number.
NumberUtils.createNumber("Array cannot be empty.")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1691
# --- translated method: test1691 ---
byteArray0 = JArrayJObject((4), JClass("JByte"))
byteArray0[0] = JByte((-1))
byteArray0[1] = JByte((-22))
byteArray0[2] = JByte(57)
byteArray0[3] = JByte((-64))
byte0 = NumberUtils.min(byteArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
NumberUtils.createNumber("--")

# Test 1189
# --- translated method: test1189 ---
short0 = JShort((-1348))
short1 = NumberUtils.max(JShort(1337), JShort((-1348)), JShort((-64)))
doubleArray0 = JArrayJObject((7), JClass("JDouble"))
doubleArray0[0] = JDouble(JShort((-64)))
int0 = NumberUtils.min((-916), 2147483645, JInt(JShort(1337)))
short2 = JShort(0)
short3 = NumberUtils.toShort("0x", JShort(1337))
# Declared exception: java.lang.NumberFormatException
# For input string: \"\"
NumberUtils.createNumber("0x")
} catch(Throwable t) {
verifyOracleException(t)

# Test 490
# --- translated method: test490 ---
byteArray0 = JArrayJObject((4), JClass("JByte"))
byteArray0[0] = JByte((-1))
byteArray0[1] = JByte((-22))
byte0 = JByte(57)
byteArray0[2] = JByte(57)
byte1 = JByte((-64))
byteArray0[3] = JByte((-64))
byte2 = NumberUtils.min(byteArray0)
string0 = "Aborting to protect against StackOverflowError - output of one loop is the input of another"
# Declared exception: java.lang.NumberFormatException
# Aborting to protect against StackOverflowError - output of one loop is the input of another is not a valid number.
NumberUtils.createNumber("Aborting to protect against StackOverflowError - output of one loop is the input of another")
} catch(Throwable t) {
verifyOracleException(t)

# Test 4802
# --- translated method: test4802 ---
# Declared exception: java.lang.NumberFormatException
# Aborting to protect against StackOverflowErro - output o one loop is Fhe input of another is not a valid number.
NumberUtils.createNumber("Aborting to protect against StackOverflowErro - output o one loop is Fhe input of another")
} catch(Throwable t) {
verifyOracleException(t)

# Test 9546
# --- translated method: test9546 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"n4\"
NumberUtils.createNumber("n4")
} catch(Throwable t) {
verifyOracleException(t)
