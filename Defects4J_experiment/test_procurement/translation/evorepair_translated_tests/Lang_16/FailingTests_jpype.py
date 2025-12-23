# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_16\FailingTests.java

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

# Test 15858
# --- translated method: test15858 ---
# Declared exception: java.lang.NumberFormatException
# MsJ7UnCiHF8\":.EnR is not a valid number.
NumberUtils.createNumber("MsJ7UnCiHF8\":.EnR")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15744
# --- translated method: test15744 ---
# Declared exception: java.lang.NumberFormatException
# -0KXNFD is not a valid number.
NumberUtils.createNumber("-0KXNFD")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15707
# --- translated method: test15707 ---
# Declared exception: java.lang.NumberFormatException
# /?,K\u0007I`hKeG is not a valid number.
NumberUtils.createNumber("/?,K\u0007I`hKeG")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15334
# --- translated method: test15334 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("-0X\"scObf_@reJz;GQy))0")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15706
# --- translated method: test15706 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("0X.")
} catch(Throwable t) {
verifyOracleException(t)

# Test 14544
# --- translated method: test14544 ---
# Declared exception: java.lang.NumberFormatException
# sun.text.Normalizer is not available is not a valid number.
NumberUtils.createNumber("sun.text.Normalizer is not available")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15404
# --- translated method: test15404 ---
# Declared exception: java.lang.NumberFormatException
# -0XThreshold must not be negative is not a valid number.
NumberUtils.createNumber("-0XThreshold must not be negative")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15053
# --- translated method: test15053 ---
# Declared exception: java.lang.NumberFormatException
# #0U|D?_%.y>-J*'$ is not a valid number.
NumberUtils.createNumber("#0U|D?_%.y>-J*'$")
} catch(Throwable t) {
verifyOracleException(t)

# Test 13489
# --- translated method: test13489 ---
# Declared exception: java.lang.NumberFormatException
# .*~%on)4e is not a valid number.
NumberUtils.createNumber(".*~%on)4e")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15293
# --- translated method: test15293 ---
# Declared exception: java.lang.NumberFormatException
# hRd4.F0v<&H;]3YF is not a valid number.
NumberUtils.createNumber("hRd4.F0v<&H;]3YF")
} catch(Throwable t) {
verifyOracleException(t)

# Test 13704
# --- translated method: test13704 ---
float0 = NumberUtils.toFloat("^J")
string0 = "0X^Jz:/\"uj JFloat(0),F"
# Declared exception: java.lang.NumberFormatException
# 0X^Jz:/\"uj 0f,F is not a valid number.
NumberUtils.createNumber("0X^Jz:/\"uj JFloat(0),F")
} catch(Throwable t) {
verifyOracleException(t)

# Test 12260
# --- translated method: test12260 ---
float0 = NumberUtils.FLOAT_ZERO
float1 = NumberUtils.FLOAT_MINUS_ONE
float2 = NumberUtils.toFloat(".FbcKo9bj3.upbHT")
# Declared exception: java.lang.NumberFormatException
# CEDN is not a valid number.
NumberUtils.createNumber("CEDN")
} catch(Throwable t) {
verifyOracleException(t)

# Test 13626
# --- translated method: test13626 ---
# Declared exception: java.lang.NumberFormatException
# ?y3l is not a valid number.
NumberUtils.createNumber("?y3l")
} catch(Throwable t) {
verifyOracleException(t)

# Test 13588
# --- translated method: test13588 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("0d.")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15641
# --- translated method: test15641 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("d.")
} catch(Throwable t) {
verifyOracleException(t)

# Test 12843
# --- translated method: test12843 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("-0X\"scObf_@reez;GQy))0")
} catch(Throwable t) {
verifyOracleException(t)

# Test 14821
# --- translated method: test14821 ---
# Declared exception: java.lang.NumberFormatException
# E*i) is not a valid number.
NumberUtils.createNumber("E*i)")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15874
# --- translated method: test15874 ---
# Declared exception: java.lang.NumberFormatException
# mt6AGr( is not a valid number.
NumberUtils.createNumber("mt6AGr(")
} catch(Throwable t) {
verifyOracleException(t)

# Test 13153
# --- translated method: test13153 ---
number0 = NumberUtils.createNumber_original(JObject(None, JClass("java.lang.String")))
int0 = NumberUtils.min(1896, 1739, 2139)
long0 = NumberUtils.createLong(JObject(None, JClass("java.lang.String")))
long1 = NumberUtils.max(JLong(2139), JLong(1896), JLong(1739))
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("Minimum abbreviation width with offset is 7")
} catch(Throwable t) {
verifyOracleException(t)

# Test 13916
# --- translated method: test13916 ---
# Declared exception: java.lang.NumberFormatException
# SecurityException occurred is not a valid number.
NumberUtils.createNumber("SecurityException occurred")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15914
# --- translated method: test15914 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("-0X\"scOxf_@reJz;GQy))0")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15682
# --- translated method: test15682 ---
string0 = "+-0XNFD"
# Declared exception: java.lang.NumberFormatException
# +-0XNFD is not a valid number.
NumberUtils.createNumber("+-0XNFD")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15815
# --- translated method: test15815 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("2Jrg4`[d'96Sk2-e0")
} catch(Throwable t) {
verifyOracleException(t)

# Test 14387
# --- translated method: test14387 ---
# Declared exception: java.lang.NumberFormatException
# -0XNFD is not a valid number.
NumberUtils.createNumber("-0XNFD")
} catch(Throwable t) {
verifyOracleException(t)

# Test 9115
# --- translated method: test9115 ---
short0 = Short(JShort((-33)))
# Declared exception: java.lang.NumberFormatException
# 3=ul is not a valid number.
NumberUtils.createNumber("3=ul")
} catch(Throwable t) {
verifyOracleException(t)

# Test 11173
# --- translated method: test11173 ---
# Declared exception: java.lang.NumberFormatException
# normal`ze is not a valid number.
NumberUtils.createNumber("normal`ze")
} catch(Throwable t) {
verifyOracleException(t)

# Test 14557
# --- translated method: test14557 ---
# Declared exception: java.lang.NumberFormatException
# )tw=$'F!0e!JTo is not a valid number.
NumberUtils.createNumber(")tw=$'F!0e!JTo")
} catch(Throwable t) {
verifyOracleException(t)

# Test 9901
# --- translated method: test9901 ---
float0 = NumberUtils.FLOAT_ZERO
float1 = NumberUtils.FLOAT_ONE
double0 = NumberUtils.toDouble("-0XStrings mus not be None", (-4221.499145))
short0 = Short(JShort((-1)))
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("...")
} catch(Throwable t) {
verifyOracleException(t)

# Test 4606
# --- translated method: test4606 ---
byte0 = NumberUtils.toByte("NFD", JByte(34))
float0 = NumberUtils.toFloat("--taUy5CiHDZ$")
# Declared exception: java.lang.NumberFormatException
# NFD is not a valid number.
NumberUtils.createNumber("NFD")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3841
# --- translated method: test3841 ---
int0 = NumberUtils.toInt(" is not a valid number.", 65)
number0 = NumberUtils.createNumber_original(JObject(None, JClass("java.lang.String")))
byte0 = JByte(108)
byteArray0 = JArrayJObject((4), JClass("JByte"))
byteArray0[0] = JByte(108)
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("Minimum abbreviation width with offset is 7")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3631
# --- translated method: test3631 ---
string0 = "6-Xl"
# Declared exception: java.lang.NumberFormatException
# 6-Xl is not a valid number.
NumberUtils.createNumber("6-Xl")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3114
# --- translated method: test3114 ---
byte0 = NumberUtils.toByte("p{InCombiningDiacriticalMarks}+", JByte(1))
byte1 = NumberUtils.toByte("u]", JByte(1))
doubleArray0 = JArrayJObject((2), JClass("JDouble"))
doubleArray0[0] = JDouble(JByte(2))
doubleArray0[1] = JDouble(JByte(1))
double0 = NumberUtils.min(doubleArray0)
float0 = NumberUtils.max(JFloat(1.0), (JFloat(-1.9659724)), Float.NaN)
float1 = NumberUtils.toFloat("u]")
int0 = NumberUtils.toInt("The stripAccentsJObject(method requires at least Java 1.6 or a Sun JVM", JClass("CharSequence")))
int1 = NumberUtils.toInt(JObject(None, JClass("java.lang.String")), 70)
int2 = NumberUtils.toInt("(txv")
# Declared exception: java.lang.NumberFormatException
# For input string: \"-normalize\"
NumberUtils.createNumber("-0xnormalize")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2706
# --- translated method: test2706 ---
# Declared exception: java.lang.NumberFormatException
# -0X is not a valid number.
NumberUtils.createNumber("-0X")
} catch(Throwable t) {
verifyOracleException(t)

# Test 8671
# --- translated method: test8671 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"y3\"
NumberUtils.createNumber("y3")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1476
# --- translated method: test1476 ---
byte0 = NumberUtils.toByte("java.text.Normalizer is not available", JByte(100))
byte1 = NumberUtils.min(JByte(46), JByte(46), JByte(100))
doubleArray0 = JArrayJObject((1), JClass("JDouble"))
double0 = NumberUtils.min(doubleArray0)
float0 = NumberUtils.max(JFloat(2840.0), JFloat(0.0), (JFloat(-1.0)))
float1 = NumberUtils.toFloat("u]")
int0 = NumberUtils.toInt("java.text.Normalizer is not available")
int1 = NumberUtils.toInt("u]", (-916))
int2 = NumberUtils.toInt("-0xnormalize")
# Declared exception: java.lang.NumberFormatException
# 0-(0<(N[4.>mhSnqr~ is not a valid number.
NumberUtils.createNumber("0-(0<(N[4.>mhSnqr~")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1340
# --- translated method: test1340 ---
string0 = ""
boolean0 = NumberUtils.isDigits("")
doubleArray0 = JArrayJObject((4), JClass("JDouble"))
doubleArray0[0] = (-1930.25617)
doubleArray0[1] = (-113.0)
doubleArray0[2] = (-1836.9405)
doubleArray0[3] = (-3005.4255)
double0 = NumberUtils.min(doubleArray0)
string1 = "L-eNa6A5$==acp"
# Declared exception: java.lang.NumberFormatException
# 0X is not a valid number. is not a valid number.
NumberUtils.createNumber("0X is not a valid number.")
} catch(Throwable t) {
verifyOracleException(t)

# Test 7406
# --- translated method: test7406 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"-s+\"
NumberUtils.createNumber("-0xs+")
} catch(Throwable t) {
verifyOracleException(t)

# Test 866
# --- translated method: test866 ---
long0 = NumberUtils.min((JLong(-472)), JLong(5931), (JLong(-12)))
# Declared exception: java.lang.NumberFormatException
# normalize is not a valid number.
NumberUtils.createNumber("normalize")
} catch(Throwable t) {
verifyOracleException(t)

# Test 678
# --- translated method: test678 ---
boolean0 = NumberUtils.isDigits("")
byte0 = NumberUtils.toByte("H,?c{#4U9+*!~X|,AW")
intArray0 = JArrayJObject((3), JClass("JInt"))
intArray0[0] = JInt(JByte(0))
intArray0[1] = (-867)
intArray0[2] = JInt(JByte(0))
int0 = NumberUtils.max(intArray0)
long0 = NumberUtils.max(JLong(0), JLong(0), JLong(1947))
long1 = NumberUtils.min(JLong(0), JLong(1), (JLong(-1)))
double0 = NumberUtils.toDouble("")
floatArray0 = JArrayJObject((2), JClass("JFloat"))
floatArray0[0] = JFloat(JLong(1))
floatArray0[1] = JFloat(0)
float0 = NumberUtils.max(floatArray0)
longArray0 = JArrayJObject((4), JClass("JLong"))
longArray0[0] = (JLong(-1))
longArray0[1] = JLong(0)
longArray0[3] = JLong(1947)
long2 = NumberUtils.max(longArray0)
# Declared exception: java.lang.NumberFormatException
# ^Jz:/\"uj 0f,F is not a valid number.
NumberUtils.createNumber_original("^Jz:/\"uj JFloat(0),F")
} catch(Throwable t) {
verifyOracleException(t)

# Test 548
# --- translated method: test548 ---
int0 = 65
int1 = NumberUtils.toInt(") Im][Yw", 65)
string0 = None
number0 = NumberUtils.createNumber_original(JObject(None, JClass("java.lang.String")))
int2 = NumberUtils.min(65, 65, 2)
long0 = NumberUtils.max((JLong(-897)), (JLong(-897)), JLong(65))
byte0 = JByte(108)
byteArray0 = JArrayJObject((8), JClass("JByte"))
byteArray0[0] = JByte(108)
byteArray0[1] = JByte(108)
byteArray0[2] = JByte(108)
byteArray0[3] = JByte(108)
byteArray0[4] = JByte(108)
byteArray0[5] = JByte(108)
byteArray0[6] = JByte(108)
byteArray0[7] = JByte(108)
byte1 = NumberUtils.min(byteArray0)
int3 = NumberUtils.toInt(JObject(None, JClass("java.lang.String")), JInt(JByte(108)))
string1 = "sun.text.Normalizer is not available"
# Declared exception: java.lang.NumberFormatException
# sun.text.Normalizer is not available is not a valid number.
NumberUtils.createNumber_original("sun.text.Normalizer is not available")
} catch(Throwable t) {
verifyOracleException(t)

# Test 461
# --- translated method: test461 ---
float0 = NumberUtils.toFloat("kP*1")
# Declared exception: java.lang.NumberFormatException
# A blank string is not a valid number
NumberUtils.createNumber("")
} catch(Throwable t) {
verifyOracleException(t)

# Test 379
# --- translated method: test379 ---
string0 = "taUy5CiHDZ$"
float0 = (JFloat(-1510.6239))
float1 = NumberUtils.toFloat("taUy5CiHDZ$", (JFloat(-1510.6239)))
double0 = NumberUtils.toDouble("taUy5CiHDZ$")
boolean0 = NumberUtils.isDigits("taUy5CiHDZ$")
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
byte0 = NumberUtils.toByte("#%1-^j)-1S<", JByte(115))
double1 = NumberUtils.min(doubleArray0)
# Declared exception: java.lang.NumberFormatException
# -;T~XhF is not a valid number.
NumberUtils.createNumber("-;T~XhF")
} catch(Throwable t) {
verifyOracleException(t)

# Test 364
# --- translated method: test364 ---
int0 = NumberUtils.toInt(") Im][Yw", 65)
number0 = NumberUtils.createNumber_original(JObject(None, JClass("java.lang.String")))
boolean0 = NumberUtils.isDigits(") Im][Yw")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# The Array must not be null
NumberUtils.min((double[]) None)
} catch(Throwable t) {
verifyOracleException(t)

# Test 80
# --- translated method: test80 ---
int0 = NumberUtils.toInt(") Im][Yw", 65)
number0 = NumberUtils.createNumber_original(JObject(None, JClass("java.lang.String")))
int1 = NumberUtils.min((-1985), 16, 2)
int2 = NumberUtils.toInt("QdhgH1O;P3`o\ff97")
shortArray0 = JArrayJObject((4), JClass("JShort"))
shortArray0[0] = JShort(32)
shortArray0[1] = JShort(2643)
shortArray0[2] = JShort((-33))
shortArray0[3] = JShort(0)
short0 = NumberUtils.max(shortArray0)
short1 = NumberUtils.max(JShort(32), JShort(101), JShort(32))
double0 = NumberUtils.max(JDouble(JShort(0)), JDouble(JShort(32)), JDouble(2))
# Undeclared exception: java.lang.NumberFormatException
# For input string: \"_2p/ce)W):rEWyJ^/F\"
NumberUtils.createLong("_2p/ce)W):rEWyJ^/F")
} catch(Throwable t) {
verifyOracleException(t)

# Test 76
# --- translated method: test76 ---
string0 = "Minimum abbreviation width is 4"
byte0 = JByte(0)
byte1 = NumberUtils.toByte("Minimum abbreviation width is 4", JByte(0))
double0 = NumberUtils.max(555.0, JDouble(JByte(0)), JDouble(JByte(0)))
intArray0 = JArrayJObject((5), JClass("JInt"))
intArray0[0] = JInt(JByte(0))
intArray0[1] = JInt(JByte(0))
intArray0[2] = JInt(JByte(0))
intArray0[3] = JInt(JByte(0))
intArray0[4] = JInt(JByte(0))
int0 = NumberUtils.max(intArray0)
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber_original("Minimum abbreviation width is 4")
} catch(Throwable t) {
verifyOracleException(t)

# Test 8628
# --- translated method: test8628 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber_original("Minimum abbreviation width is 4")
} catch(Throwable t) {
verifyOracleException(t)

# Test 54
# --- translated method: test54 ---
string0 = "^Jz:/\"uj JFloat(0),F"
long0 = NumberUtils.toLong("^Jz:/\"uj JFloat(0),F")
double0 = NumberUtils.min(JDouble(JLong(0)), JDouble(JLong(0)), 1.0)
long1 = JLong(438)
long2 = NumberUtils.max(JLong(438), JLong(438), JLong(438))
short0 = NumberUtils.min(JShort(527), JShort(527), JShort(2375))
float0 = NumberUtils.max(JFloat(JLong(438)), JFloat(JShort(527)), JFloat(JShort(527)))
boolean0 = NumberUtils.isNumber("")
numberUtils0 = NumberUtils()
# Declared exception: java.lang.NumberFormatException
# ^Jz:/\"uj 0f,F is not a valid number.
NumberUtils.createNumber_original("^Jz:/\"uj JFloat(0),F")
} catch(Throwable t) {
verifyOracleException(t)

# Test 11732
# --- translated method: test11732 ---
# Declared exception: java.lang.NumberFormatException
# <-^Jz:/\"uj 0f,F is not a valid number.
NumberUtils.createNumber("<-^Jz:/\"uj JFloat(0),F")
} catch(Throwable t) {
verifyOracleException(t)

# Test 38
# --- translated method: test38 ---
int0 = 101
int1 = 0
int2 = 571
int3 = NumberUtils.max(101, 0, 571)
float0 = NumberUtils.createFloat(JObject(None, JClass("java.lang.String")))
# Declared exception: java.lang.NumberFormatException
# Strings must not be null is not a valid number.
NumberUtils.createNumber_original("Strings must not be None")
} catch(Throwable t) {
verifyOracleException(t)

# Test 24
# --- translated method: test24 ---
float0 = NumberUtils.toFloat(" is not a valid number.")
# Declared exception: java.lang.NumberFormatException
# is not a valid number. is not a valid number.
NumberUtils.createNumber(" is not a valid number.")
} catch(Throwable t) {
verifyOracleException(t)

# Test 22
# --- translated method: test22 ---
byte0 = JByte((-113))
byte1 = NumberUtils.max(JByte((-1)), JByte((-113)), JByte((-113)))
# Declared exception: java.lang.NumberFormatException
# vX-M is not a valid number.
NumberUtils.createNumber_original("vX-M")
} catch(Throwable t) {
verifyOracleException(t)

# Test 16
# --- translated method: test16 ---
boolean0 = NumberUtils.isDigits("!8wSV=(GLMW^")
boolean1 = NumberUtils.isNumber("!8wSV=(GLMW^")
# Undeclared exception: java.lang.NumberFormatException
# For input string: \"The Array must not be null\"
NumberUtils.createLong("The Array must not be None")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2
# --- translated method: test2 ---
string0 = ""
# Declared exception: java.lang.NumberFormatException
# A blank string is not a valid number
NumberUtils.createNumber("")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3523
# --- translated method: test3523 ---
# Declared exception: java.lang.NumberFormatException
# vs  is not a valid number.
NumberUtils.createNumber(" vs ")
} catch(Throwable t) {
verifyOracleException(t)

# Test 461
# --- translated method: test461 ---
float0 = NumberUtils.toFloat("kP*1")
# Declared exception: java.lang.NumberFormatException
# A blank string is not a valid number
NumberUtils.createNumber("")
} catch(Throwable t) {
verifyOracleException(t)

# Test 379
# --- translated method: test379 ---
string0 = "taUy5CiHDZ$"
float0 = (JFloat(-1510.6239))
float1 = NumberUtils.toFloat("taUy5CiHDZ$", (JFloat(-1510.6239)))
double0 = NumberUtils.toDouble("taUy5CiHDZ$")
boolean0 = NumberUtils.isDigits("taUy5CiHDZ$")
doubleArray0 = JArrayJObject((8), JClass("JDouble"))
byte0 = NumberUtils.toByte("#%1-^j)-1S<", JByte(115))
double1 = NumberUtils.min(doubleArray0)
# Declared exception: java.lang.NumberFormatException
# -;T~XhF is not a valid number.
NumberUtils.createNumber("-;T~XhF")
} catch(Throwable t) {
verifyOracleException(t)

# Test 11732
# --- translated method: test11732 ---
# Declared exception: java.lang.NumberFormatException
# <-^Jz:/\"uj 0f,F is not a valid number.
NumberUtils.createNumber("<-^Jz:/\"uj JFloat(0),F")
} catch(Throwable t) {
verifyOracleException(t)

# Test 24
# --- translated method: test24 ---
float0 = NumberUtils.toFloat(" is not a valid number.")
# Declared exception: java.lang.NumberFormatException
# is not a valid number. is not a valid number.
NumberUtils.createNumber(" is not a valid number.")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2
# --- translated method: test2 ---
string0 = ""
# Declared exception: java.lang.NumberFormatException
# A blank string is not a valid number
NumberUtils.createNumber("")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3523
# --- translated method: test3523 ---
# Declared exception: java.lang.NumberFormatException
# vs  is not a valid number.
NumberUtils.createNumber(" vs ")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15753
# --- translated method: test15753 ---
# Declared exception: java.lang.NumberFormatException
# The Array must not be null is not a valid number.
NumberUtils.createNumber("The Array must not be None")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15467
# --- translated method: test15467 ---
number0 = NumberUtils.createNumber("0")
# Declared exception: java.lang.NumberFormatException
# -0XENt$ is not a valid number.
NumberUtils.createNumber("-0XENt$")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15858
# --- translated method: test15858_dup1 ---
# Declared exception: java.lang.NumberFormatException
# java.text.Normalizer is not a valid number.
NumberUtils.createNumber("java.text.Normalizer")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15101
# --- translated method: test15101 ---
# Declared exception: java.lang.NumberFormatException
# Y%D.3**asV;D>^Kj!z> is not a valid number.
NumberUtils.createNumber("Y%D.3**asV;D>^Kj!z>")
} catch(Throwable t) {
verifyOracleException(t)

# Test 13134
# --- translated method: test13134 ---
# Declared exception: java.lang.NumberFormatException
# IllegalAccessExceptQon occurred is not a valid number.
NumberUtils.createNumber("IllegalAccessExceptQon occurred")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15407
# --- translated method: test15407 ---
# Declared exception: java.lang.NumberFormatException
# Kf is not a valid number.
NumberUtils.createNumber("Kf")
} catch(Throwable t) {
verifyOracleException(t)

# Test 14171
# --- translated method: test14171 ---
# Declared exception: java.lang.NumberFormatException
# e]k is not a valid number.
NumberUtils.createNumber("e]k")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15530
# --- translated method: test15530 ---
# Declared exception: java.lang.NumberFormatException
# #.T9<k is not a valid number.
NumberUtils.createNumber("#.T9<k")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15580
# --- translated method: test15580 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"Uzk9\"
NumberUtils.createNumber("Uzk9")
} catch(Throwable t) {
verifyOracleException(t)

# Test 13410
# --- translated method: test13410 ---
# Declared exception: java.lang.NumberFormatException
# D is not a valid number.
NumberUtils.createNumber("D")
} catch(Throwable t) {
verifyOracleException(t)

# Test 13114
# --- translated method: test13114 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("0_Z<9f8ec;RDxVq7W7")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15934
# --- translated method: test15934 ---
# Declared exception: java.lang.NumberFormatException
# A blank string is not a valid number
NumberUtils.createNumber("")
} catch(Throwable t) {
verifyOracleException(t)

# Test 12799
# --- translated method: test12799 ---
string0 = "QZS.m^s]z]B-dH2"
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("QZS.m^s]z]B-dH2")
} catch(Throwable t) {
verifyOracleException(t)

# Test 13639
# --- translated method: test13639 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("*R~g%a.")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15919
# --- translated method: test15919 ---
# Declared exception: java.lang.NumberFormatException
# ]AU is not a valid number.
NumberUtils.createNumber("]AU")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15576
# --- translated method: test15576 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("Minimum abbre%iation width is 4")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15805
# --- translated method: test15805 ---
byte0 = Byte(JByte(34))
numberUtils0 = NumberUtils()
string0 = "ENt$"
# Declared exception: java.lang.NumberFormatException
# ENt$ is not a valid number.
NumberUtils.createNumber("ENt$")
} catch(Throwable t) {
verifyOracleException(t)

# Test 14306
# --- translated method: test14306 ---
# Declared exception: java.lang.NumberFormatException
# 0XIllegalAccessExceptQon occurred is not a valid number.
NumberUtils.createNumber("0XIllegalAccessExceptQon occurred")
} catch(Throwable t) {
verifyOracleException(t)

# Test 8975
# --- translated method: test8975 ---
# Declared exception: java.lang.NumberFormatException
# -0X is not a valid number.
NumberUtils.createNumber("-0X")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15453
# --- translated method: test15453 ---
short0 = Short(JShort(0))
number0 = NumberUtils.createNumber("0")
numberUtils0 = NumberUtils()
boolean0 = NumberUtils.isDigits("0")
integer0 = Integer(JInt(numberUtils0.INTEGER_ONE))
float0 = NumberUtils.toFloat("0", JFloat(0.0))
# Declared exception: java.lang.NumberFormatException
# (QE is not a valid number.
NumberUtils.createNumber("(QE")
} catch(Throwable t) {
verifyOracleException(t)

# Test 14307
# --- translated method: test14307 ---
# Declared exception: java.lang.NumberFormatException
# 0X--decompose is not a valid number.
NumberUtils.createNumber("0X--decompose")
} catch(Throwable t) {
verifyOracleException(t)

# Test 13542
# --- translated method: test13542 ---
# Declared exception: java.lang.NumberFormatException
# e is not a valid number.
NumberUtils.createNumber("e")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15750
# --- translated method: test15750 ---
# Declared exception: java.lang.NumberFormatException
# -UD'XZb)=L is not a valid number.
NumberUtils.createNumber("-UD'XZb)=L")
} catch(Throwable t) {
verifyOracleException(t)

# Test 9785
# --- translated method: test9785 ---
number0 = NumberUtils.createNumber("0")
boolean0 = NumberUtils.isDigits("0")
# Declared exception: java.lang.NumberFormatException
# [x@p]t%< is not a valid number.
NumberUtils.createNumber("[x@p]t%<")
} catch(Throwable t) {
verifyOracleException(t)

# Test 7472
# --- translated method: test7472 ---
# Declared exception: java.lang.NumberFormatException
# _Kf-qHJxe is not a valid number.
NumberUtils.createNumber("_Kf-qHJxe")
} catch(Throwable t) {
verifyOracleException(t)

# Test 4988
# --- translated method: test4988 ---
string0 = "..."
int0 = NumberUtils.toInt("...")
boolean0 = NumberUtils.isDigits("+_8K")
long0 = (JLong(-450))
long1 = JLong(451)
long2 = NumberUtils.max((JLong(-1481)), JLong(0), JLong(4143))
byte0 = NumberUtils.min(JByte((-11)), JByte((-9)), JByte((-37)))
byte1 = Byte(JByte(85))
numberUtils0 = NumberUtils()
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("...")
} catch(Throwable t) {
verifyOracleException(t)

# Test 4985
# --- translated method: test4985 ---
byteArray0 = JArrayJObject((4), JClass("JByte"))
byteArray0[3] = JByte(109)
int0 = NumberUtils.min(JInt(JByte(0)), 162, 2725)
boolean0 = NumberUtils.isNumber(JObject(None, JClass("java.lang.String")))
byte0 = Byte(JByte(69))
long0 = NumberUtils.min((JLong(-710)), (JLong(-710)), JLong(JByte(109)))
number0 = NumberUtils.createNumber("--decompose")
double0 = NumberUtils.max(2468.41276182, JDouble(JByte(69)), JDouble(JByte(69)))
long1 = NumberUtils.toLong("B(N~@]16{{r\"`k", JLong(0))
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("6UyZv:e-3OF;6")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3604
# --- translated method: test3604 ---
string0 = "0_Z<9f8ec;RDxVq7W7"
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber_original("0_Z<9f8ec;RDxVq7W7")
} catch(Throwable t) {
verifyOracleException(t)

# Test 12098
# --- translated method: test12098 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("Minimum abbreviation width is 4")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3158
# --- translated method: test3158 ---
boolean0 = NumberUtils.isNumber("Fx-0xq")
byteArray0 = JArrayJObject((9), JClass("JByte"))
byteArray0[0] = JByte(91)
byteArray0[1] = JByte(91)
byteArray0[2] = JByte(4)
byteArray0[3] = JByte((-3))
byteArray0[4] = JByte(91)
byteArray0[5] = JByte(91)
byteArray0[6] = JByte(91)
numberUtils0 = NumberUtils()
byte0 = NumberUtils.min(JByte((-21)), JByte(122), JByte((-3)))
int0 = NumberUtils.min((-275), JInt(JByte((-3))), (-1992))
numberUtils1 = NumberUtils()
string0 = "b?Xyy-?cSup{j~75"
string1 = "AD"
# Declared exception: java.lang.NumberFormatException
# AD is not a valid number.
NumberUtils.createNumber_original("AD")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3053
# --- translated method: test3053 ---
short0 = NumberUtils.toShort("e]k")
short1 = NumberUtils.toShort("NFD", JShort(0))
# Declared exception: java.lang.NumberFormatException
# NFD is not a valid number.
NumberUtils.createNumber("NFD")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3038
# --- translated method: test3038 ---
int0 = NumberUtils.min(109, 109, 51)
boolean0 = NumberUtils.isNumber("`i@1KN0WR7 2C=!I(")
byte0 = JByte(70)
byte1 = NumberUtils.min(JByte(70), JByte(108), JByte(14))
intArray0 = JArrayJObject((18), JClass("JInt"))
intArray0[0] = JInt(JByte(70))
intArray0[1] = 109
float0 = NumberUtils.toFloat("`i@1KN0WR7 2C=!I(")
boolean1 = NumberUtils.isDigits("-0x")
boolean2 = NumberUtils.isNumber("z=Mt7Ii3jO,zt")
long0 = NumberUtils.min(JLong(1), JLong(1756), JLong(3569))
long1 = NumberUtils.min(JLong(2055), JLong(979), (JLong(-2081)))
# Declared exception: java.lang.NumberFormatException
# For input string: \"-\"
NumberUtils.createNumber("-0x")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2780
# --- translated method: test2780 ---
float0 = NumberUtils.min((JFloat(-119.50555)), (JFloat(-119.50555)), (JFloat(-119.50555)))
number0 = NumberUtils.createNumber_original(JObject(None, JClass("java.lang.String")))
# Declared exception: java.lang.NumberFormatException
# }0e~}u16*,xGd$LQYQQ is not a valid number.
NumberUtils.createNumber("}0e~}u16*,xGd$LQYQQ")

# Test 12098
# --- translated method: test12098 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber("Minimum abbreviation width is 4")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3158
# --- translated method: test3158 ---
boolean0 = NumberUtils.isNumber("Fx-0xq")
byteArray0 = JArrayJObject((9), JClass("JByte"))
byteArray0[0] = JByte(91)
byteArray0[1] = JByte(91)
byteArray0[2] = JByte(4)
byteArray0[3] = JByte((-3))
byteArray0[4] = JByte(91)
byteArray0[5] = JByte(91)
byteArray0[6] = JByte(91)
numberUtils0 = NumberUtils()
byte0 = NumberUtils.min(JByte((-21)), JByte(122), JByte((-3)))
int0 = NumberUtils.min((-275), JInt(JByte((-3))), (-1992))
numberUtils1 = NumberUtils()
string0 = "b?Xyy-?cSup{j~75"
string1 = "AD"
# Declared exception: java.lang.NumberFormatException
# AD is not a valid number.
NumberUtils.createNumber_original("AD")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3053
# --- translated method: test3053 ---
short0 = NumberUtils.toShort("e]k")
short1 = NumberUtils.toShort("NFD", JShort(0))
# Declared exception: java.lang.NumberFormatException
# NFD is not a valid number.
NumberUtils.createNumber("NFD")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3038
# --- translated method: test3038 ---
int0 = NumberUtils.min(109, 109, 51)
boolean0 = NumberUtils.isNumber("`i@1KN0WR7 2C=!I(")
byte0 = JByte(70)
byte1 = NumberUtils.min(JByte(70), JByte(108), JByte(14))
intArray0 = JArrayJObject((18), JClass("JInt"))
intArray0[0] = JInt(JByte(70))
intArray0[1] = 109
float0 = NumberUtils.toFloat("`i@1KN0WR7 2C=!I(")
boolean1 = NumberUtils.isDigits("-0x")
boolean2 = NumberUtils.isNumber("z=Mt7Ii3jO,zt")
long0 = NumberUtils.min(JLong(1), JLong(1756), JLong(3569))
long1 = NumberUtils.min(JLong(2055), JLong(979), (JLong(-2081)))
# Declared exception: java.lang.NumberFormatException
# For input string: \"-\"
NumberUtils.createNumber("-0x")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3053
# --- translated method: test3053 ---
short0 = NumberUtils.toShort("e]k")
short1 = NumberUtils.toShort("NFD", JShort(0))
# Declared exception: java.lang.NumberFormatException
# NFD is not a valid number.
NumberUtils.createNumber("NFD")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3038
# --- translated method: test3038 ---
int0 = NumberUtils.min(109, 109, 51)
boolean0 = NumberUtils.isNumber("`i@1KN0WR7 2C=!I(")
byte0 = JByte(70)
byte1 = NumberUtils.min(JByte(70), JByte(108), JByte(14))
intArray0 = JArrayJObject((18), JClass("JInt"))
intArray0[0] = JInt(JByte(70))
intArray0[1] = 109
float0 = NumberUtils.toFloat("`i@1KN0WR7 2C=!I(")
boolean1 = NumberUtils.isDigits("-0x")
boolean2 = NumberUtils.isNumber("z=Mt7Ii3jO,zt")
long0 = NumberUtils.min(JLong(1), JLong(1756), JLong(3569))
long1 = NumberUtils.min(JLong(2055), JLong(979), (JLong(-2081)))
# Declared exception: java.lang.NumberFormatException
# For input string: \"-\"
NumberUtils.createNumber("-0x")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2164
# --- translated method: test2164 ---
int0 = NumberUtils.min(102, 102, 51)
boolean0 = NumberUtils.isNumber("`i@1KN0WR7 2C=!I(")
byte0 = NumberUtils.min(JByte(70), JByte(108), JByte(14))
intArray0 = JArrayJObject((18), JClass("JInt"))
intArray0[0] = JInt(JByte(70))
intArray0[1] = 102
intArray0[2] = JInt(JByte(108))
intArray0[3] = JInt(JByte(70))
intArray0[4] = (-1740)
intArray0[5] = 51
intArray0[6] = 51
intArray0[7] = JInt(JByte(108))
int1 = Byte(JByte(14))
long0 = NumberUtils.min(JLong(70), JLong(JByte(70)), JLong(0))
# Declared exception: java.lang.NumberFormatException
# java.text.Normalizer is not available is not a valid number.
NumberUtils.createNumber("java.text.Normalizer is not available")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1301
# --- translated method: test1301 ---
int0 = NumberUtils.min(5, 10, (-3122))
short0 = Short(JShort(0))
string0 = "0"
number0 = NumberUtils.createNumber("0")
float0 = NumberUtils.max((JFloat(-1.0)), (JFloat(-1.0)), JFloat((-3122)))
short1 = NumberUtils.toShort("0")
numberUtils0 = NumberUtils()
shortArray0 = JArrayJObject((2), JClass("JShort"))
shortArray0[0] = JShort(0)
byte0 = NumberUtils.min(JByte(69), JByte(numberUtils0.BYTE_ZERO), JByte((-110)))
int1 = NumberUtils.min(10, JInt(numberUtils0.BYTE_ONE), 2147483645)
numberUtils1 = NumberUtils()
# Declared exception: java.lang.NumberFormatException
# Illegal embedded sign character
NumberUtils.createNumber_original("b?Xyy-?cSup{j~75")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1209
# --- translated method: test1209 ---
string0 = "e]k"
short0 = NumberUtils.toShort("e]k")
string1 = "-0Xvc6x%\"y@\"}]^atM/>S"
byte0 = JByte((-64))
byteArray0 = JArrayJObject((3), JClass("JByte"))
byteArray0[0] = JByte((-64))
byteArray0[1] = JByte((-64))
byteArray0[2] = JByte(89)
byte1 = NumberUtils.min(byteArray0)
byte2 = NumberUtils.max(byteArray0)
# Declared exception: java.lang.NumberFormatException
# e]k is not a valid number.
NumberUtils.createNumber("e]k")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1209
# --- translated method: test1209 ---
string0 = "e]k"
short0 = NumberUtils.toShort("e]k")
string1 = "-0Xvc6x%\"y@\"}]^atM/>S"
byte0 = JByte((-64))
byteArray0 = JArrayJObject((3), JClass("JByte"))
byteArray0[0] = JByte((-64))
byteArray0[1] = JByte((-64))
byteArray0[2] = JByte(89)
byte1 = NumberUtils.min(byteArray0)
byte2 = NumberUtils.max(byteArray0)
# Declared exception: java.lang.NumberFormatException
# e]k is not a valid number.
NumberUtils.createNumber("e]k")

# Test 1160
# --- translated method: test1160 ---
boolean0 = NumberUtils.isNumber("sG=2a$k'V\u0007*pd{9")
boolean1 = NumberUtils.isNumber("RQuS$n&H?a)J=gM6yKD")
byte0 = NumberUtils.min(JByte(68), JByte(0), JByte(29))
byte1 = Byte(JByte(29))
numberUtils0 = NumberUtils()
string0 = "[a"
# Declared exception: java.lang.NumberFormatException
# For input string: \"sG=2a$\"
NumberUtils.createNumber_original("sG=2a$k'V\u0007*pd{9")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1132
# --- translated method: test1132 ---
short0 = NumberUtils.toShort("e]k")
# Declared exception: java.lang.NumberFormatException
# -0Xvc6x%\"y@\"}]^atM/>S is not a valid number.
NumberUtils.createNumber("-0Xvc6x%\"y@\"}]^atM/>S")
} catch(Throwable t) {
verifyOracleException(t)

# Test 712
# --- translated method: test712 ---
int0 = (-3107)
int1 = NumberUtils.min(5, 10, (-3107))
short0 = JShort(0)
string0 = "]#3M`"
short1 = Short(JShort(0))
string1 = "0x"
# Declared exception: java.lang.NumberFormatException
# For input string: \"\"
NumberUtils.createNumber("0x")
} catch(Throwable t) {
verifyOracleException(t)

# Test 9245
# --- translated method: test9245 ---
# Declared exception: java.lang.NumberFormatException
# For input string: \"0~n\"
NumberUtils.createNumber("0x0~n")
} catch(Throwable t) {
verifyOracleException(t)

# Test 436
# --- translated method: test436 ---
boolean0 = NumberUtils.isDigits("7KyIen:KZAr<%io")
floatArray0 = JArrayJObject((1), JClass("JFloat"))
float0 = NumberUtils.max(floatArray0)
boolean1 = NumberUtils.isDigits("^&_~INew+-XL{")
int0 = NumberUtils.toInt("7KyIen:KZAr<%io")
string0 = None
shortArray0 = JArrayJObject((0), JClass("JShort"))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Array cannot be empty.
NumberUtils.max(shortArray0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 86
# --- translated method: test86 ---
byte0 = NumberUtils.min(JByte((-59)), JByte((-59)), JByte((-105)))
byte1 = NumberUtils.toByte("]#3M`")
byteArray0 = JArrayJObject((4), JClass("JByte"))
byteArray0[0] = JByte((-59))
byteArray0[1] = JByte((-105))
byteArray0[2] = JByte((-105))
byteArray0[3] = JByte((-105))
byte2 = NumberUtils.min(byteArray0)
numberUtils0 = NumberUtils()
boolean0 = NumberUtils.isNumber("]#3M`")
# Declared exception: java.lang.NumberFormatException
# ]#3M` is not a valid number.
NumberUtils.createNumber_original("]#3M`")
} catch(Throwable t) {
verifyOracleException(t)

# Test 84
# --- translated method: test84 ---
boolean0 = NumberUtils.isDigits("")
string0 = "A blank string is not a valid number"
boolean1 = NumberUtils.isDigits("A blank string is not a valid number")
long0 = (JLong(-2516))
long1 = NumberUtils.max((JLong(-2516)), (JLong(-2516)), (JLong(-503)))
double0 = NumberUtils.max(1.0, 1155.03, JDouble((JLong(-2516))))
# Undeclared exception: java.lang.NumberFormatException
# For input string: \"A blank string is not a valid number\"
NumberUtils.createLong("A blank string is not a valid number")
} catch(Throwable t) {
verifyOracleException(t)

# Test 70
# --- translated method: test70 ---
string0 = "IllegalAccessException occurred"
# Declared exception: java.lang.NumberFormatException
# IllegalAccessException occurred is not a valid number.
NumberUtils.createNumber_original("IllegalAccessException occurred")
} catch(Throwable t) {
verifyOracleException(t)

# Test 8177
# --- translated method: test8177 ---
# Declared exception: java.lang.NumberFormatException
# Abo}ting to protect against StackOverflowError - output of one loop is thj iput of another is not a valid number.
NumberUtils.createNumber("Abo}ting to protect against StackOverflowError - output of one loop is thj iput of another")

# Test 8735
# --- translated method: test8735 ---
# Declared exception: java.lang.NumberFormatException
# IllegalAccessException occurred is not a valid number.
NumberUtils.createNumber("IllegalAccessException occurred")
} catch(Throwable t) {
verifyOracleException(t)

# Test 14
# --- translated method: test14 ---
double0 = NumberUtils.max(0.0, 2504.8, 0.0)
byte0 = NumberUtils.max(JByte(0), JByte(0), JByte(101))
intArray0 = JArrayJObject((4), JClass("JInt"))
intArray0[0] = JInt(JByte(101))
intArray0[1] = JInt(JByte(0))
intArray0[2] = JInt(JByte(0))
intArray0[3] = JInt(JByte(101))
int0 = NumberUtils.min(intArray0)
byteArray0 = JArrayJObject((3), JClass("JByte"))
byteArray0[0] = JByte(101)
byteArray0[1] = JByte(0)
byteArray0[2] = JByte(0)
byte1 = NumberUtils.max(byteArray0)
boolean0 = NumberUtils.isDigits("_lMgoJ 4m")
# Declared exception: java.lang.NumberFormatException
# _lMgoJ 4m is not a valid number.
NumberUtils.createNumber("_lMgoJ 4m")
} catch(Throwable t) {
verifyOracleException(t)

# Test 12477
# --- translated method: test12477 ---
boolean0 = NumberUtils.isDigits("-0X8A1^W!Dq<d")
# Declared exception: java.lang.NumberFormatException
# -0X8A1^W!Dq<d is not a valid number.
NumberUtils.createNumber("-0X8A1^W!Dq<d")
} catch(Throwable t) {
verifyOracleException(t)

# Test 5634
# --- translated method: test5634 ---
# Declared exception: java.lang.NumberFormatException
# QZS.m^s]z]B-dHN is not a valid number.
NumberUtils.createNumber("QZS.m^s]z]B-dHN")
} catch(Throwable t) {
verifyOracleException(t)

# Test 12871
# --- translated method: test12871 ---
# Declared exception: java.lang.NumberFormatException
# Illegal embedded sign character
NumberUtils.createNumber("-0X&d$0($J+5")
} catch(Throwable t) {
verifyOracleException(t)

# Test 13762
# --- translated method: test13762 ---
# Declared exception: java.lang.NumberFormatException
# no message in exception (getMessage() returned null)
NumberUtils.createNumber(".-!Cy&/I3v)Xl0")
} catch(Throwable t) {
verifyOracleException(t)

# Test 9329
# --- translated method: test9329 ---
shortArray0 = JArrayJObject((6), JClass("JShort"))
shortArray0[0] = JShort(64)
shortArray0[1] = JShort((-2130))
shortArray0[2] = JShort((-1))
shortArray0[3] = JShort(8192)
shortArray0[4] = JShort(2287)
shortArray0[5] = JShort(3303)
short0 = NumberUtils.min(shortArray0)
# Declared exception: java.lang.NumberFormatException
# *UWS5IF is not a valid number.
NumberUtils.createNumber("*UWS5IF")
} catch(Throwable t) {
verifyOracleException(t)

# Test 12915
# --- translated method: test12915 ---
string0 = "nztH:RqVVF"
# Declared exception: java.lang.NumberFormatException
# nztH:RqVVF is not a valid number.
NumberUtils.createNumber("nztH:RqVVF")
} catch(Throwable t) {
verifyOracleException(t)

# Test 9916
# --- translated method: test9916 ---
# Declared exception: java.lang.NumberFormatException
# E|:j]DkM'=dqc[4$e is not a valid number.
NumberUtils.createNumber("E|:j]DkM'=dqc[4$e")
} catch(Throwable t) {
verifyOracleException(t)
