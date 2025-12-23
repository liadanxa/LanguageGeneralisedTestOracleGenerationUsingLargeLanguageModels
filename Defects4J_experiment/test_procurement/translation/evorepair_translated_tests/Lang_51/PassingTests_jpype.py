# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_51\PassingTests.java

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
from org.apache.commons.lang import BooleanUtils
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

# Test 16757
# --- translated method: test16757 ---
boolean0 = BooleanUtils.toBooleanObject(89, 89, 89, 89)
string0 = BooleanUtils.toStringOnOff(boolean0)
boolean1 = BooleanUtils.toBoolean("TL^;")

# Test 16076
# --- translated method: test16076 ---
boolean0 = BooleanUtils.toBoolean("tj^")
integer0 = Integer((-634))
integer1 = Integer((-634))
boolean1 = BooleanUtils.toBooleanObject(integer1)
string0 = BooleanUtils.toStringOnOff(boolean1)
boolean2 = BooleanUtils.toBoolean("', has a length less than 2")
boolean3 = BooleanUtils.toBoolean("{up")

# Test 10383
# --- translated method: test10383 ---
boolean0 = BooleanUtils.toBoolean_original("!`")
boolean1 = BooleanUtils.toBoolean_original(JObject(None, JClass("java.lang.String")))
string0 = BooleanUtils.toStringTrueFalse(False)
boolean2 = BooleanUtils.toBoolean("TL^;")

# Test 5765
# --- translated method: test5765 ---
boolean0 = BooleanUtils.toBoolean_original("-0x")
string0 = BooleanUtils.toStringYesNo(True)
int0 = BooleanUtils.toInteger(False)
boolean1 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
string1 = BooleanUtils.toStringTrueFalse(False)
string2 = BooleanUtils.toString(False, "-0x", "False")
boolean2 = BooleanUtils.toBoolean("ShY}")

# Test 10383
# --- translated method: test10383 ---
boolean0 = BooleanUtils.toBoolean_original("!`")
boolean1 = BooleanUtils.toBoolean_original(JObject(None, JClass("java.lang.String")))
string0 = BooleanUtils.toStringTrueFalse(False)
boolean2 = BooleanUtils.toBoolean("TL^;")

# Test 5765
# --- translated method: test5765 ---
boolean0 = BooleanUtils.toBoolean_original("-0x")
string0 = BooleanUtils.toStringYesNo(True)
int0 = BooleanUtils.toInteger(False)
boolean1 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
string1 = BooleanUtils.toStringTrueFalse(False)
string2 = BooleanUtils.toString(False, "-0x", "False")
boolean2 = BooleanUtils.toBoolean("ShY}")

# Test 1545
# --- translated method: test1545 ---
boolean0 = True
boolean1 = Boolean(True)
integer0 = Integer(0)
integer1 = BooleanUtils.toIntegerObject(boolean1, integer0, integer0, integer0)
int0 = 18
integer2 = Integer(18)
integer3 = Integer(18)
integer4 = Integer(0)
boolean2 = BooleanUtils.toBooleanObject(integer2, integer0, integer3, integer4)
boolean3 = BooleanUtils.toBoolean("op")

# Test 1159
# --- translated method: test1159 ---
boolean0 = Boolean.TRUE
string0 = BooleanUtils.toStringTrueFalse(boolean0)
boolean1 = BooleanUtils.toBoolean("True")

# Test 204
# --- translated method: test204 ---
boolean0 = Boolean.TRUE
string0 = BooleanUtils.toStringTrueFalse(boolean0)
boolean1 = BooleanUtils.toBoolean("True")

# Test 88
# --- translated method: test88 ---
boolean0 = True
boolean1 = Boolean(True)
integer0 = Integer(0)
integer1 = BooleanUtils.toIntegerObject(boolean1, integer0, integer0, integer0)
integer2 = Integer(0)
integer3 = Integer(0)
integer4 = Integer(0)
boolean2 = BooleanUtils.toBooleanObject(integer2, integer0, integer3, integer4)
boolean3 = BooleanUtils.toBoolean("on")

# Test 60
# --- translated method: test60 ---
boolean0 = BooleanUtils.toBooleanObject("False")
string0 = BooleanUtils.toStringYesNo(boolean0)
boolean1 = None
string1 = BooleanUtils.toStringTrueFalse(JObject(None, JClass("java.lang.Boolean")))
string2 = "The Integer did not match any specified value"
boolean2 = BooleanUtils.toBoolean("The Integer did not match any specified value")

# Test 40
# --- translated method: test40 ---
boolean0 = BooleanUtils.toBoolean_original("-0x")
boolean1 = BooleanUtils.toBoolean("-0x")

# Test 28
# --- translated method: test28 ---
boolean0 = Boolean(True)
integer0 = BooleanUtils.toIntegerObject(boolean0)
boolean1 = BooleanUtils.isNotFalse(boolean0)
boolean2 = BooleanUtils.toBooleanObject("")
boolean3 = BooleanUtils.isFalse(JObject(None, JClass("java.lang.Boolean")))
string0 = BooleanUtils.toStringYesNo(JObject(None, JClass("java.lang.Boolean")))
boolean4 = BooleanUtils.toBooleanObject("@a:Ec44o*qLJI")
booleanArray0 = JArrayJObject((5), JClass("JBoolean"))
booleanArray0[0] = True
booleanArray0[1] = True
booleanArray0[2] = True
booleanArray0[3] = True
booleanArray0[4] = True
boolean5 = BooleanUtils.xor(booleanArray0)
boolean6 = BooleanUtils.toBooleanDefaultIfNull(JObject(None, JClass("java.lang.Boolean")), True)
string1 = BooleanUtils.toStringTrueFalse(True)
boolean7 = BooleanUtils.toBoolean_original("")
boolean8 = BooleanUtils.toBooleanObject("@a:Ec44o*qLJI", "@a:Ec44o*qLJI", JObject(None, JClass("java.lang.String")), "Q43]5Psc|")
boolean9 = BooleanUtils.isNotTrue(boolean0)
string2 = BooleanUtils.toString(True, JObject(None, JClass("java.lang.String")), "M.5 Fi4<g!")
string3 = BooleanUtils.toStringOnOff(boolean0)
boolean10 = BooleanUtils.toBoolean("0x")

# Test 11104
# --- translated method: test11104 ---
boolean0 = BooleanUtils.toBoolean("`")
boolean1 = BooleanUtils.toBoolean_original("=?)N+61")
boolean2 = BooleanUtils.toBoolean("=?)N+61")
string0 = BooleanUtils.toStringYesNo(True)
boolean3 = BooleanUtils.toBoolean("O ")
boolean4 = BooleanUtils.toBoolean("`")

# Test 4955
# --- translated method: test4955 ---
boolean0 = BooleanUtils.toBoolean("A blank string is not a valid number")
boolean1 = BooleanUtils.toBooleanObject("A blank string is not a valid number")
string0 = BooleanUtils.toStringOnOff(JObject(None, JClass("java.lang.Boolean")))
boolean2 = BooleanUtils.toBoolean("O[s9")

# Test 20634
# --- translated method: test20634 ---
boolean0 = BooleanUtils.toBoolean("To(")
boolean1 = BooleanUtils.toBoolean("dyFb\"X[#")

# Test 17979
# --- translated method: test17979 ---
boolean0 = BooleanUtils.toBoolean("2N")
boolean1 = False
string0 = BooleanUtils.toStringOnOff(True)
boolean2 = BooleanUtils.toBoolean("on")

# Test 17556
# --- translated method: test17556 ---
boolean0 = BooleanUtils.toBoolean("tdY")
boolean1 = BooleanUtils.toBoolean("2N")
string0 = BooleanUtils.toStringOnOff(False)
boolean2 = BooleanUtils.toBoolean("tdY")

# Test 3807
# --- translated method: test3807 ---
string0 = BooleanUtils.toStringTrueFalse(True)
boolean0 = BooleanUtils.toBoolean_original("True")
booleanUtils0 = BooleanUtils()
boolean1 = BooleanUtils.toBoolean("Y^ZL")

# Test 1169
# --- translated method: test1169 ---
int0 = 290
boolean0 = BooleanUtils.toBooleanObject(290)
string0 = BooleanUtils.toStringOnOff(False)
boolean1 = BooleanUtils.toBoolean_original("off")
integer0 = BooleanUtils.toIntegerObject(boolean0)
booleanUtils0 = BooleanUtils()
boolean2 = BooleanUtils.toBoolean("off")

# Test 465
# --- translated method: test465 ---
int0 = 290
boolean0 = BooleanUtils.toBooleanObject(290)
string0 = BooleanUtils.toStringOnOff(True)
boolean1 = BooleanUtils.toBoolean_original("on")
integer0 = BooleanUtils.toIntegerObject(boolean0)
booleanUtils0 = BooleanUtils()
boolean2 = BooleanUtils.toBoolean("on")

# Test 1999
# --- translated method: test1999 ---
int0 = 0
boolean0 = BooleanUtils.toBooleanObject(0, 0, 0, 0)
string0 = BooleanUtils.toStringTrueFalse(boolean0)
boolean1 = BooleanUtils.toBooleanObject("True")
boolean2 = BooleanUtils.negate(boolean1)
boolean3 = BooleanUtils.toBoolean_original("True")
string1 = BooleanUtils.toString(False, "True", "The String did not match any specified value")
boolean4 = Boolean.FALSE
boolean5 = BooleanUtils.toBoolean(boolean4)

# Test 44
# --- translated method: test44 ---
boolean0 = BooleanUtils.toBoolean("r?ooo#l9lpJr>BP@h0o")
string0 = BooleanUtils.toStringYesNo(False)
boolean1 = Boolean("/Y/)5aSv$n\")qdA#^:S")
boolean2 = BooleanUtils.toBoolean(boolean1)

# Test 14
# --- translated method: test14 ---
string0 = BooleanUtils.toStringOnOff(False)
boolean0 = BooleanUtils.toBooleanObject(465)
boolean1 = BooleanUtils.isNotFalse(boolean0)
boolean2 = BooleanUtils.isNotTrue(boolean0)
boolean3 = BooleanUtils.toBoolean_original("")
boolean4 = BooleanUtils.toBooleanObject(0, 465, 0, 0)
string1 = BooleanUtils.toString(boolean0, "", "off", "")
boolean5 = BooleanUtils.toBoolean_original(JObject(None, JClass("java.lang.String")))
boolean6 = BooleanUtils.toBoolean(boolean0)

# Test 17931
# --- translated method: test17931 ---
boolean0 = BooleanUtils.toBoolean("YPC")
boolean1 = BooleanUtils.toBoolean("YPC")

# Test 19043
# --- translated method: test19043 ---
boolean0 = BooleanUtils.toBoolean("YPC")
boolean1 = BooleanUtils.toBoolean("YPC")
boolean2 = BooleanUtils.toBoolean_original("+\">r")
booleanArray0 = JArray(JClass("java.lang.Boolean"))(4)
boolean3 = Boolean.valueOf(True)
booleanArray0[0] = boolean3
boolean4 = BooleanUtils.toBoolean("YPC")

# Test 1604
# --- translated method: test1604 ---
boolean0 = BooleanUtils.toBooleanObject((-4020), 0, (-4020), 0)
boolean1 = BooleanUtils.negate(boolean0)
string0 = BooleanUtils.toStringOnOff(boolean1)
boolean2 = BooleanUtils.toBoolean_original(":")
boolean3 = BooleanUtils.toBoolean("org.apache.commons.lang.BooleanUtils")
string1 = BooleanUtils.toStringTrueFalse(True)
integer0 = Integer(0)
integer1 = BooleanUtils.toIntegerObject(False, integer0, integer0)
integer2 = Integer((-4020))
integer3 = BooleanUtils.toIntegerObject(False, integer0, integer1)
integer4 = Integer((-4020))
integer5 = BooleanUtils.toIntegerObject(False, integer4, integer2)
string2 = BooleanUtils.toStringOnOff(boolean0)
int0 = BooleanUtils.toInteger(False)
booleanUtils0 = BooleanUtils()
boolean4 = BooleanUtils.toBoolean("True")

# Test 1108
# --- translated method: test1108 ---
boolean0 = BooleanUtils.toBooleanObject((-4020), 0, (-4020), 0)
boolean1 = BooleanUtils.negate(boolean0)
string0 = BooleanUtils.toStringOnOff(boolean1)
boolean2 = BooleanUtils.toBoolean_original("on")
boolean3 = BooleanUtils.toBoolean("org.apache.commons.lang.BooleanUtils")

# Test 1050
# --- translated method: test1050 ---
string0 = BooleanUtils.toStringTrueFalse(True)
boolean0 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))

# Test 992
# --- translated method: test992 ---
boolean0 = True
boolean1 = Boolean.valueOf(True)
boolean2 = BooleanUtils.toBoolean("TB6h")

# Test 11339
# --- translated method: test11339 ---
integer0 = Integer(1)
boolean0 = BooleanUtils.toBooleanObject(integer0)
boolean1 = BooleanUtils.toBoolean("u;>")
boolean2 = BooleanUtils.toBoolean_original("ON2bS")
boolean3 = BooleanUtils.toBoolean("u;>")

# Test 4872
# --- translated method: test4872 ---
boolean0 = BooleanUtils.toBooleanObject(826)
string0 = BooleanUtils.toStringTrueFalse(boolean0)
boolean1 = BooleanUtils.toBooleanDefaultIfNull(boolean0, True)
boolean2 = BooleanUtils.toBoolean_original("True")
boolean3 = BooleanUtils.toBooleanObject(120)
integer0 = Integer(120)
boolean4 = Boolean(False)
string1 = BooleanUtils.toStringYesNo(boolean4)
boolean5 = BooleanUtils.toBooleanObject((-450))
boolean6 = BooleanUtils.toBooleanObject((-450))
boolean7 = BooleanUtils.toBoolean("True")

# Test 2321
# --- translated method: test2321 ---
boolean0 = BooleanUtils.toBooleanObject(826)
string0 = BooleanUtils.toStringTrueFalse(boolean0)
boolean1 = BooleanUtils.toBooleanDefaultIfNull(boolean0, True)
boolean2 = BooleanUtils.toBoolean_original("True")
boolean3 = BooleanUtils.toBooleanObject(120)
integer0 = Integer(120)
integer1 = BooleanUtils.toIntegerObject(boolean3, integer0, integer0, integer0)
boolean4 = BooleanUtils.toBooleanObject(120, 120, 120, 839)
boolean5 = BooleanUtils.toBooleanObject(integer0)
boolean6 = BooleanUtils.toBoolean((-900))
boolean7 = BooleanUtils.toBoolean("w j7w,D0snbTvIGRx3#")

# Test 1758
# --- translated method: test1758 ---
boolean0 = BooleanUtils.toBooleanObject(826)
string0 = BooleanUtils.toStringOnOff(boolean0)
boolean1 = BooleanUtils.toBooleanDefaultIfNull(boolean0, True)
boolean2 = BooleanUtils.toBoolean_original("on")
boolean3 = BooleanUtils.toBooleanObject(120)
integer0 = Integer(120)
integer1 = BooleanUtils.toIntegerObject(boolean3, integer0, integer0, integer0)
boolean4 = BooleanUtils.toBooleanObject(120, 120, 120, 839)
boolean5 = BooleanUtils.toBooleanObject(integer0)
boolean6 = BooleanUtils.toBoolean((-900))
boolean7 = BooleanUtils.toBoolean("w j7w,D0snbTvIGRx3#")

# Test 1604
# --- translated method: test1604_dup1 ---
boolean0 = BooleanUtils.toBooleanObject(826)
string0 = BooleanUtils.toStringYesNo(boolean0)
boolean1 = True
boolean2 = BooleanUtils.toBooleanDefaultIfNull(boolean0, True)
boolean3 = BooleanUtils.toBoolean_original("yes")
boolean4 = BooleanUtils.toBooleanObject(120)
integer0 = Integer(120)
integer1 = BooleanUtils.toIntegerObject(boolean4, integer0, integer0, integer0)
boolean5 = BooleanUtils.toBooleanObject(120, 120, 120, 839)
boolean6 = BooleanUtils.toBooleanObject(integer0)
boolean7 = BooleanUtils.toBoolean("yes")

# Test 2
# --- translated method: test2 ---
boolean0 = BooleanUtils.toBoolean(";>")
boolean1 = Boolean(";>")
boolean2 = BooleanUtils.negate(boolean1)
string0 = BooleanUtils.toStringOnOff(False)
boolean3 = True
boolean4 = BooleanUtils.toBooleanObject(True)
int0 = BooleanUtils.toInteger(False, 114, 114)
integer0 = Integer(114)
boolean5 = BooleanUtils.toBoolean(integer0, integer0, integer0)

# Test 15481
# --- translated method: test15481 ---
boolean0 = BooleanUtils.toBoolean("on")
boolean1 = BooleanUtils.toBoolean_original("L")
boolean2 = BooleanUtils.toBooleanObject("on", "L", "on", "L")
boolean3 = BooleanUtils.isNotTrue(boolean2)
string0 = BooleanUtils.toStringTrueFalse(True)
boolean4 = BooleanUtils.toBoolean_original("0rg];X.^!sv`")
boolean5 = BooleanUtils.toBoolean("The Integer did not match either specified value")
boolean6 = BooleanUtils.toBoolean_original("t%FP")
integer0 = Integer(625)
integer1 = Integer.getInteger("The Integer did not match either specified value", integer0)
int0 = 45
integer2 = Integer(678)
integer3 = Integer(45)
boolean7 = BooleanUtils.toBooleanObject(integer3)
boolean8 = BooleanUtils.toBoolean("True")

# Test 14812
# --- translated method: test14812 ---
string0 = BooleanUtils.toStringTrueFalse(True)
boolean0 = BooleanUtils.toBoolean_original("ue")
boolean1 = BooleanUtils.toBoolean("True")

# Test 15740
# --- translated method: test15740 ---
boolean0 = BooleanUtils.toBoolean("r4yew")
boolean1 = Boolean.valueOf("r4yew")
boolean2 = BooleanUtils.toBoolean_original("w7t")
boolean3 = BooleanUtils.toBoolean("TxuBq68(p~")
boolean4 = BooleanUtils.toBoolean("c")
boolean5 = BooleanUtils.toBoolean("w7t")
string0 = BooleanUtils.toString(False, "t3#", "c")
boolean6 = BooleanUtils.toBoolean("yes")

# Test 16095
# --- translated method: test16095 ---
string0 = "on"
boolean0 = BooleanUtils.toBoolean("on")
boolean1 = BooleanUtils.toBoolean_original("jbM7u;[~Q ;M")
boolean2 = BooleanUtils.toBoolean("Tff")
boolean3 = BooleanUtils.toBoolean("tfa")

# Test 13453
# --- translated method: test13453 ---
boolean0 = BooleanUtils.toBoolean_original("jbM7u;[~Q ;M")
boolean1 = BooleanUtils.toBoolean("off")
boolean2 = BooleanUtils.toBoolean("t3#")

# Test 12579
# --- translated method: test12579 ---
boolean0 = BooleanUtils.toBoolean("on")
boolean1 = BooleanUtils.toBoolean_original("jbM7u;[~Q ;M")
boolean2 = BooleanUtils.toBoolean("Tff")
boolean3 = BooleanUtils.toBoolean("tfa")

# Test 16159
# --- translated method: test16159 ---
boolean0 = BooleanUtils.toBoolean_original("jbM7u;[~Q ;M")
boolean1 = BooleanUtils.toBoolean("off")
string0 = "Y]-c"
boolean2 = BooleanUtils.toBoolean("t3#")

# Test 16086
# --- translated method: test16086 ---
boolean0 = BooleanUtils.toBoolean("jbM7u;[~Q ;M")
boolean1 = BooleanUtils.toBoolean("of")
boolean2 = BooleanUtils.toBoolean("t3#")

# Test 13861
# --- translated method: test13861 ---
boolean0 = BooleanUtils.toBoolean("on")
boolean1 = BooleanUtils.toBoolean_original("L")
boolean2 = BooleanUtils.toBooleanObject("on", "L", "on", "L")
boolean3 = BooleanUtils.isNotTrue(boolean2)
string0 = BooleanUtils.toStringTrueFalse(True)
boolean4 = BooleanUtils.toBoolean_original("0rg];X.^!sv`")
boolean5 = BooleanUtils.toBoolean("The Integer did not match either specified value")
boolean6 = BooleanUtils.toBoolean_original("t%FP")
integer0 = Integer(102)
integer1 = Integer(625)
integer2 = Integer.getInteger("The Integer did not match either specified value", integer1)
int0 = 45
integer3 = Integer(678)
integer4 = Integer(45)
boolean7 = BooleanUtils.toBooleanObject(integer4)
boolean8 = BooleanUtils.toBoolean("True")

# Test 11934
# --- translated method: test11934 ---
boolean0 = BooleanUtils.toBoolean("on")
boolean1 = BooleanUtils.toBoolean_original("jbM7u;[~Q ;M")
boolean2 = BooleanUtils.toBoolean_original("Tff")
boolean3 = BooleanUtils.toBooleanObject(117)
boolean4 = BooleanUtils.toBoolean("off")

# Test 9076
# --- translated method: test9076 ---
boolean0 = Boolean("yn")
boolean1 = BooleanUtils.toBooleanObject(117)
boolean2 = BooleanUtils.negate(boolean1)
boolean3 = BooleanUtils.isFalse(boolean2)
boolean4 = BooleanUtils.toBoolean("OL")

# Test 7705
# --- translated method: test7705 ---
string0 = "on"
boolean0 = BooleanUtils.toBoolean("on")
int0 = 117
boolean1 = BooleanUtils.toBooleanObject(117)
boolean2 = BooleanUtils.negate(boolean1)
boolean3 = BooleanUtils.isNotTrue(boolean2)
string1 = "OL"
boolean4 = BooleanUtils.toBoolean("OL")

# Test 5099
# --- translated method: test5099 ---
boolean0 = BooleanUtils.toBoolean((-233))
boolean1 = BooleanUtils.toBooleanObject("")
boolean2 = BooleanUtils.isFalse(JObject(None, JClass("java.lang.Boolean")))
boolean3 = BooleanUtils.isNotFalse(JObject(None, JClass("java.lang.Boolean")))
boolean4 = BooleanUtils.isTrue(JObject(None, JClass("java.lang.Boolean")))
boolean5 = BooleanUtils.toBoolean_original("")
boolean6 = Boolean.valueOf(JObject(None, JClass("java.lang.String")))
boolean7 = BooleanUtils.isFalse(boolean6)
boolean8 = BooleanUtils.toBoolean_original("-0x")
boolean9 = Boolean.valueOf("Array element ")
boolean10 = BooleanUtils.isFalse(boolean6)
boolean11 = BooleanUtils.toBoolean("-0x")
boolean12 = Boolean.valueOf("Array element ")
boolean13 = BooleanUtils.toBoolean_original("<pv`O,")
boolean14 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))

# Test 2612
# --- translated method: test2612 ---
boolean0 = BooleanUtils.toBoolean("yes")
string0 = "The String did not match either specified value"
boolean1 = BooleanUtils.toBoolean("%x,v/}]h")

# Test 1166
# --- translated method: test1166 ---
int0 = 1159
boolean0 = BooleanUtils.toBooleanObject(0, 102, 0, 1159)
booleanUtils0 = BooleanUtils()
boolean1 = BooleanUtils.toBoolean("i1", "i1", "<]2?@p7TSIg>")
boolean2 = BooleanUtils.toBoolean("i1")

# Test 8
# --- translated method: test8 ---
int0 = 1159
boolean0 = BooleanUtils.toBooleanObject(0, 102, 0, 1159)
booleanUtils0 = BooleanUtils()
boolean1 = BooleanUtils.toBoolean("i1", "i1", "<]2?@p7TSIg>")
boolean2 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))

# Test 6
# --- translated method: test6 ---
booleanUtils0 = BooleanUtils()
boolean0 = BooleanUtils.toBoolean("~/ LpSwzo7")

# Test 12198
# --- translated method: test12198 ---
boolean0 = True
string0 = BooleanUtils.toStringYesNo(True)
string1 = BooleanUtils.toStringTrueFalse(True)
boolean1 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
boolean2 = BooleanUtils.toBoolean(" /")

# Test 11447
# --- translated method: test11447 ---
string0 = BooleanUtils.toStringYesNo(True)
string1 = BooleanUtils.toStringTrueFalse(True)
boolean0 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))
boolean1 = BooleanUtils.toBoolean(" /")

# Test 3347
# --- translated method: test3347 ---
boolean0 = Boolean("")
boolean1 = BooleanUtils.isFalse(boolean0)
integer0 = Integer(3)
integer1 = Integer.getInteger("", 3)
integer2 = BooleanUtils.toIntegerObject(boolean0, integer0, integer1, integer0)
boolean2 = BooleanUtils.toBoolean(663)
int0 = BooleanUtils.toInteger(True)
booleanArray0 = JArrayJObject((8), JClass("JBoolean"))
booleanArray0[0] = True
booleanArray0[1] = True
booleanArray0[2] = True
booleanArray0[3] = True
booleanArray0[4] = True
booleanArray0[5] = True
booleanArray0[6] = True
booleanArray0[7] = True
boolean3 = BooleanUtils.xor(booleanArray0)
boolean4 = BooleanUtils.toBoolean_original("")
boolean5 = Boolean.TRUE
string0 = BooleanUtils.toStringTrueFalse(boolean5)
string1 = BooleanUtils.toStringYesNo(True)
string2 = ""
boolean6 = Boolean.valueOf("bjVt")
boolean7 = BooleanUtils.toBoolean("bjVt")

# Test 38
# --- translated method: test38_dup1 ---
boolean0 = False
string0 = BooleanUtils.toStringOnOff(False)
boolean1 = BooleanUtils.toBooleanObject(120)
integer0 = Integer(0)
integer1 = BooleanUtils.toIntegerObject(boolean1, integer0, integer0, integer0)
integer2 = Integer.getInteger("off")
integer3 = BooleanUtils.toIntegerObject(boolean1, JObject(None, JClass("java.lang.Integer")), integer1, JObject(None, JClass("java.lang.Integer")))
boolean2 = BooleanUtils.toBooleanObject(integer1)
booleanUtils0 = BooleanUtils()
booleanArray0 = JArrayJObject((9), JClass("JBoolean"))
booleanArray0[0] = False
booleanArray0[1] = False
booleanArray0[2] = False
booleanArray0[3] = False
booleanArray0[4] = False
booleanArray0[5] = False
booleanArray0[6] = False
booleanArray0[7] = False
booleanArray0[8] = False
boolean3 = BooleanUtils.xor(booleanArray0)
integer4 = Integer(0)
integer5 = Integer(0)
integer6 = Integer.getInteger("y*?Dyi@F*eWj", integer1)
boolean4 = BooleanUtils.toBoolean(integer4, integer5, integer6)
boolean5 = BooleanUtils.toBoolean("off")

# Test 20307
# --- translated method: test20307 ---
boolean0 = BooleanUtils.toBoolean("sf")

# Test 12560
# --- translated method: test12560 ---
boolean0 = BooleanUtils.toBoolean("oR")
boolean1 = BooleanUtils.toBoolean("0x")

# Test 3707
# --- translated method: test3707 ---
string0 = "True"
boolean0 = BooleanUtils.toBoolean("on")

# Test 1763
# --- translated method: test1763 ---
boolean0 = BooleanUtils.toBooleanObject(True)
boolean1 = BooleanUtils.toBooleanObject(568)
boolean2 = BooleanUtils.toBoolean(boolean1)
string0 = "True"
boolean3 = BooleanUtils.toBoolean("True")

# Test 15706
# --- translated method: test15706 ---
boolean0 = Boolean("0>x")
boolean1 = BooleanUtils.toBoolean_original("T&<")
boolean2 = BooleanUtils.toBoolean("0>x")

# Test 7834
# --- translated method: test7834 ---
boolean0 = BooleanUtils.toBoolean("v.Q")

# Test 2194
# --- translated method: test2194 ---
int0 = BooleanUtils.toInteger(True)
boolean0 = BooleanUtils.toBoolean_original("")
boolean1 = BooleanUtils.toBooleanObject(893)
string0 = "-0x"
string1 = BooleanUtils.toString(boolean1, "", "{}", "-0x")
int1 = 0
boolean2 = BooleanUtils.toBooleanObject(0)
boolean3 = BooleanUtils.negate(boolean2)
boolean4 = BooleanUtils.negate(boolean2)
boolean5 = BooleanUtils.toBoolean("-0x")

# Test 749
# --- translated method: test749 ---
string0 = "*-"
boolean0 = BooleanUtils.toBoolean("*-")

# Test 3959
# --- translated method: test3959 ---
boolean0 = False
int0 = BooleanUtils.toInteger(False)
int1 = BooleanUtils.toInteger(False)
string0 = BooleanUtils.toStringOnOff(False)
boolean1 = BooleanUtils.toBoolean_original("TMS<")
booleanArray0 = JArrayJObject((5), JClass("JBoolean"))
booleanArray0[0] = False
booleanArray0[1] = False
booleanArray0[2] = False
booleanArray0[3] = False
booleanArray0[4] = False
boolean2 = BooleanUtils.xor(booleanArray0)
integer0 = Integer(116)
boolean3 = Boolean(True)
boolean4 = BooleanUtils.isTrue(JObject(False, JClass("java.lang.Boolean")))
boolean5 = BooleanUtils.toBoolean("off")

# Test 32
# --- translated method: test32 ---
string0 = BooleanUtils.toStringOnOff(False)
boolean0 = BooleanUtils.toBoolean("off")
boolean1 = BooleanUtils.toBoolean(1759)

# Test 6339
# --- translated method: test6339 ---
boolean0 = BooleanUtils.toBoolean_original("3Y")
boolean1 = BooleanUtils.toBooleanObject(", Length: 0")
integer0 = Integer((-2525))
integer1 = Integer((-113))
boolean2 = BooleanUtils.toBooleanObject(integer1)
integer2 = Integer.getInteger(", Length: ")
string0 = BooleanUtils.toStringYesNo(True)
boolean3 = BooleanUtils.toBoolean("yes")

# Test 6862
# --- translated method: test6862 ---
boolean0 = BooleanUtils.toBoolean("off")
booleanUtils0 = BooleanUtils()
boolean1 = BooleanUtils.toBoolean("{}")

# Test 8238
# --- translated method: test8238 ---
boolean0 = BooleanUtils.toBoolean("off")
booleanUtils0 = BooleanUtils()
boolean1 = BooleanUtils.toBoolean("{}")

# Test 4052
# --- translated method: test4052 ---
boolean0 = BooleanUtils.toBoolean("oN!f")

# Test 2372
# --- translated method: test2372 ---
string0 = BooleanUtils.toStringOnOff(True)
boolean0 = BooleanUtils.toBooleanObject("on")
string1 = BooleanUtils.toStringYesNo(boolean0)
string2 = BooleanUtils.toStringTrueFalse(True)
boolean1 = BooleanUtils.toBoolean_original("on")
boolean2 = BooleanUtils.toBooleanObject(102, 102, 0, 0)
integer0 = Integer(1241)
boolean3 = BooleanUtils.toBooleanObject(False)
boolean4 = BooleanUtils.toBoolean("True", "True", "Array cannot be empty.")
booleanUtils0 = BooleanUtils()
boolean5 = BooleanUtils.toBoolean("True")

# Test 651
# --- translated method: test651 ---
string0 = "ff"
boolean0 = BooleanUtils.toBoolean("ff")

# Test 5
# --- translated method: test5 ---
string0 = BooleanUtils.toStringOnOff(True)
boolean0 = BooleanUtils.toBooleanObject("on")
string1 = BooleanUtils.toStringYesNo(boolean0)
string2 = BooleanUtils.toStringTrueFalse(True)
boolean1 = BooleanUtils.toBoolean_original("on")
boolean2 = BooleanUtils.toBooleanObject(102, 102, 0, 0)
integer0 = Integer(1241)
integer1 = Integer(0)
boolean3 = BooleanUtils.toBooleanObject(integer0, integer0, integer0, integer1)
boolean4 = BooleanUtils.isFalse(boolean3)
string3 = BooleanUtils.toStringYesNo(boolean2)
boolean5 = BooleanUtils.toBoolean(boolean2)

# Test 14519
# --- translated method: test14519 ---
boolean0 = Boolean.FALSE
string0 = BooleanUtils.toStringOnOff(boolean0)
boolean1 = BooleanUtils.toBoolean("O@")

# Test 2055
# --- translated method: test2055 ---
int0 = BooleanUtils.toInteger(True, 0, (-135))
boolean0 = BooleanUtils.toBooleanObject(True)
string0 = BooleanUtils.toStringTrueFalse(True)
integer0 = Integer((-357))
boolean1 = BooleanUtils.toBooleanObject(integer0, integer0, integer0, integer0)
boolean2 = BooleanUtils.toBoolean("True")
boolean3 = BooleanUtils.toBoolean("]Hv'ek")
string1 = BooleanUtils.toStringYesNo(True)
integer1 = BooleanUtils.toIntegerObject(boolean1, integer0, integer0, JObject(None, JClass("java.lang.Integer")))
string2 = BooleanUtils.toStringOnOff(True)
boolean4 = BooleanUtils.isNotTrue(boolean1)
boolean5 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.Integer")), JObject(None, JClass("java.lang.Integer")), integer0)
boolean6 = Boolean(True)
boolean7 = Boolean.FALSE
integer2 = BooleanUtils.toIntegerObject(boolean7)
boolean8 = BooleanUtils.toBooleanObject(0, 0, 0, 0)
boolean9 = BooleanUtils.toBoolean("on")

# Test 45
# --- translated method: test45 ---
boolean0 = None
string0 = BooleanUtils.toStringTrueFalse(JObject(None, JClass("java.lang.Boolean")))
int0 = 978
boolean1 = BooleanUtils.toBoolean(978)
boolean2 = BooleanUtils.toBooleanObject(1250, 1250, 1250, 0)
string1 = BooleanUtils.toStringOnOff(boolean2)
boolean3 = BooleanUtils.toBoolean("<Qo")

# Test 45
# --- translated method: test45 ---
boolean0 = None
string0 = BooleanUtils.toStringTrueFalse(JObject(None, JClass("java.lang.Boolean")))
int0 = 978
boolean1 = BooleanUtils.toBoolean(978)
boolean2 = BooleanUtils.toBooleanObject(1250, 1250, 1250, 0)
string1 = BooleanUtils.toStringOnOff(boolean2)
boolean3 = BooleanUtils.toBoolean("<Qo")

# Test 15366
# --- translated method: test15366 ---
string0 = "n"
boolean0 = BooleanUtils.toBoolean("n")

# Test 14520
# --- translated method: test14520 ---
boolean0 = BooleanUtils.toBoolean("n")

# Test 3741
# --- translated method: test3741 ---
boolean0 = BooleanUtils.toBoolean_original("E-")
boolean1 = BooleanUtils.toBooleanObject(95)
boolean2 = BooleanUtils.toBooleanObject(95)
string0 = BooleanUtils.toStringOnOff(False)
boolean3 = BooleanUtils.toBoolean("O")

# Test 19
# --- translated method: test19 ---
boolean0 = BooleanUtils.toBoolean("on")

# Test 5284
# --- translated method: test5284 ---
string0 = BooleanUtils.toStringTrueFalse(True)
int0 = Integer((-2099))
boolean0 = BooleanUtils.toBoolean_original("True")
boolean1 = BooleanUtils.toBoolean(2638, 2638, (-1745))
booleanUtils0 = BooleanUtils()
boolean2 = BooleanUtils.toBoolean("True")

# Test 9
# --- translated method: test9 ---
string0 = BooleanUtils.toStringTrueFalse(False)
integer0 = Integer(114)
integer1 = BooleanUtils.toIntegerObject(True, integer0, JObject(None, JClass("java.lang.Integer")))
boolean0 = BooleanUtils.toBooleanObject(integer1)
boolean1 = BooleanUtils.isNotTrue(boolean0)
int0 = BooleanUtils.toInteger(False, 2638, (-2099))
boolean2 = BooleanUtils.toBoolean_original("False")
boolean3 = BooleanUtils.toBooleanDefaultIfNull(boolean0, False)
boolean4 = BooleanUtils.toBoolean(2638, 2638, (-1745))

# Test 1423
# --- translated method: test1423 ---
boolean0 = True
boolean1 = Boolean.valueOf(True)
boolean2 = BooleanUtils.toBooleanDefaultIfNull(boolean1, False)
integer0 = Integer((-702))
string0 = BooleanUtils.toStringOnOff(True)
string1 = BooleanUtils.toStringTrueFalse(True)
boolean3 = BooleanUtils.toBoolean("True")

# Test 1155
# --- translated method: test1155 ---
boolean0 = Boolean.valueOf(True)
boolean1 = BooleanUtils.toBooleanDefaultIfNull(boolean0, False)
boolean2 = BooleanUtils.toBooleanObject(False)
string0 = BooleanUtils.toStringYesNo(boolean0)
integer0 = Integer((-2116))
integer1 = Integer.getInteger("m^T|XK%Gs`)[-p%", (-2116))
boolean3 = BooleanUtils.toBooleanObject(integer0, integer0, integer0, integer1)
boolean4 = BooleanUtils.isNotTrue(boolean3)
boolean5 = BooleanUtils.toBooleanObject(False)
string1 = BooleanUtils.toStringTrueFalse(True)
boolean6 = BooleanUtils.toBoolean_original("yes")
boolean7 = BooleanUtils.toBoolean((-2116))

# Test 155
# --- translated method: test155 ---
boolean0 = BooleanUtils.toBoolean(803)
boolean1 = BooleanUtils.toBooleanObject("[%|1Cr_cjS")
integer0 = Integer(548)
integer1 = BooleanUtils.toIntegerObject(True)
integer2 = BooleanUtils.toIntegerObject(JObject(None, JClass("java.lang.Boolean")), integer0, integer1, integer0)
string0 = BooleanUtils.toStringOnOff(True)
string1 = BooleanUtils.toStringTrueFalse(True)
boolean2 = BooleanUtils.toBoolean("on")

# Test 10934
# --- translated method: test10934 ---
boolean0 = BooleanUtils.toBoolean("}]H")
boolean1 = BooleanUtils.toBoolean_original("U-n")
int0 = 65
boolean2 = BooleanUtils.toBoolean((-2961), 78, (-2961))

# Test 10524
# --- translated method: test10524 ---
int0 = 88
boolean0 = BooleanUtils.toBoolean("The String did not match any specified value")
integer0 = Integer(88)
boolean1 = BooleanUtils.toBoolean("p98FpG:07%,6J&")
boolean2 = BooleanUtils.toBoolean_original("U-n")
int1 = 65
boolean3 = BooleanUtils.toBoolean(88, 88, 65)

# Test 11364
# --- translated method: test11364 ---
boolean0 = Boolean("no")
string0 = BooleanUtils.toStringTrueFalse(boolean0)
boolean1 = BooleanUtils.toBoolean("Q&")
integer0 = Integer((-3084))
boolean2 = BooleanUtils.toBoolean(";t|")
string1 = "F\\K`4MeG"
boolean3 = BooleanUtils.toBoolean_original("FK`4MeG")
boolean4 = BooleanUtils.toBoolean_original("on")
boolean5 = BooleanUtils.toBoolean(JObject(None, JClass("java.lang.String")))

# Test 10834
# --- translated method: test10834 ---
string0 = BooleanUtils.toStringOnOff(True)
string1 = ">tBU"
boolean0 = BooleanUtils.toBoolean("on")
boolean1 = BooleanUtils.toBoolean("True")
boolean2 = Boolean("on")
boolean3 = BooleanUtils.toBoolean(" is not a valid number.")

# Test 7213
# --- translated method: test7213 ---
string0 = BooleanUtils.toStringTrueFalse(True)
boolean0 = BooleanUtils.toBoolean("n")
string1 = "#E/+"
boolean1 = BooleanUtils.toBoolean("#E/+")
boolean2 = Boolean("#E/+")
boolean3 = BooleanUtils.toBoolean("True")

# Test 101
# --- translated method: test101 ---
string0 = BooleanUtils.toStringYesNo(True)
boolean0 = BooleanUtils.toBoolean("yes")

# Test 1215
# --- translated method: test1215 ---
boolean0 = False
string0 = BooleanUtils.toString(False, "&IW", "&IW")
string1 = BooleanUtils.toStringOnOff(False)
boolean1 = Boolean.valueOf("off")
integer0 = BooleanUtils.toIntegerObject(False)
string2 = BooleanUtils.toString(False, "/XVN{oG", "J4Oml$<*Qiu;` v")
boolean2 = BooleanUtils.toBoolean_original("&IW")
booleanArray0 = JArray(JClass("java.lang.Boolean"))(2)
booleanArray0[1] = boolean1
boolean3 = BooleanUtils.toBoolean((-2464))

# Test 15272
# --- translated method: test15272 ---
boolean0 = BooleanUtils.toBoolean("oZ")

# Test 11864
# --- translated method: test11864 ---
int0 = BooleanUtils.toInteger(False)
boolean0 = Boolean.valueOf("Y~e")
string0 = BooleanUtils.toStringTrueFalse(boolean0)
boolean1 = BooleanUtils.toBoolean("Y~e")
boolean2 = True
string1 = BooleanUtils.toStringOnOff(True)
boolean3 = BooleanUtils.toBoolean("on")

# Test 5744
# --- translated method: test5744 ---
boolean0 = BooleanUtils.toBoolean_original("E")
boolean1 = BooleanUtils.toBooleanObject("E")
boolean2 = Boolean("E")
boolean3 = BooleanUtils.toBoolean("yes")

# Test 325
# --- translated method: test325 ---
integer0 = BooleanUtils.toIntegerObject(True)
boolean0 = False
string0 = BooleanUtils.toStringOnOff(False)
boolean1 = BooleanUtils.toBoolean("off")

# Test 49
# --- translated method: test49 ---
integer0 = BooleanUtils.toIntegerObject(False)
integer1 = BooleanUtils.toIntegerObject(False, integer0, integer0)
integer2 = Integer(0)
integer3 = Integer((-719))
boolean0 = BooleanUtils.toBooleanObject(integer1, integer2, integer0, integer3)
boolean1 = BooleanUtils.toBooleanObject(True)
integer4 = BooleanUtils.toIntegerObject(True)
boolean2 = BooleanUtils.toBoolean(boolean0)
string0 = BooleanUtils.toStringTrueFalse(True)
boolean3 = BooleanUtils.toBoolean("True")
boolean4 = Boolean.valueOf(True)
string1 = BooleanUtils.toStringYesNo(boolean4)
boolean5 = BooleanUtils.toBoolean("True", "True", "")

# Test 7
# --- translated method: test7 ---
integer0 = BooleanUtils.toIntegerObject(True)
boolean0 = True
string0 = BooleanUtils.toStringOnOff(True)
boolean1 = BooleanUtils.toBoolean("on")
