# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_45\PassingTests.java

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
from org.apache.commons.lang import WordUtils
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

# Test 15173
# --- translated method: test15173 ---
charArray0 = new char[4]
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")

# Test 10610
# --- translated method: test10610 ---
charArray0 = new char[5]
charArray0[0] = 'h'
int0 = 0
string0 = WordUtils.capitalizeFully("Hal!YXDE")
string1 = WordUtils.abbreviate("", 2883, 4405, JObject(None, JClass("java.lang.String")))

# Test 20088
# --- translated method: test20088 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")

# Test 3577
# --- translated method: test3577 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")

# Test 32
# --- translated method: test32 ---
string0 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), 0, 0, JObject(None, JClass("java.lang.String")))

# Test 1346
# --- translated method: test1346 ---
int0 = 0
string0 = WordUtils.abbreviate(" ", (-240), 0, " ")

# Test 259
# --- translated method: test259 ---
charArray0 = new char[4]
string0 = WordUtils.initials("org.aache.commons.lang.WrdUtils", charArray0)
string1 = WordUtils.capitalizeFully("org.aache.commons.lang.WrdUtils")
string2 = WordUtils.swapCase("os.version")
charArray1 = new char[5]
charArray1[0] = 'S'
charArray1[1] = 'S'
charArray1[2] = 'S'
charArray1[3] = 'S'
charArray1[4] = 'D'
string3 = WordUtils.uncapitalize("o", charArray1)
string4 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), 2, 95, "org.aache.commons.lang.WrdUtils")

# Test 20626
# --- translated method: test20626 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate("", 1245, 64, "l30?sFn)\"G/40v/3j")

# Test 16192
# --- translated method: test16192 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")

# Test 2915
# --- translated method: test2915 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
charArray0 = None
string1 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), (-1137), (-393), JObject(None, JClass("java.lang.String")))

# Test 2548
# --- translated method: test2548 ---
charArray0 = new char[4]
charArray0[1] = ''
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")

# Test 23627
# --- translated method: test23627 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")

# Test 6746
# --- translated method: test6746 ---
charArray0 = new char[4]
charArray0[1] = '\u0000'
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")

# Test 1178
# --- translated method: test1178 ---
wordUtils0 = WordUtils()
string0 = WordUtils.swapCase("WDz%n$P")
string1 = WordUtils.wrap(" ", 679, JObject(None, JClass("java.lang.String")), True)
string2 = "defects4j.instrumentation.enabled"
string3 = WordUtils.capitalize("defects4j.instrumentation.enabled")
string4 = ";>uugCwKvh52Pi;h#n"
charArray0 = new char[9]
charArray0[0] = 'u'
charArray0[1] = 'L'
charArray0[2] = ']'
charArray0[3] = 'R'
charArray0[4] = ','
charArray0[5] = 'S'
charArray0[6] = '8'
charArray0[7] = 'b'
charArray0[8] = 'L'
string5 = WordUtils.initials(";>uugCwKvh52Pi;h#n", charArray0)
int0 = 0
string6 = WordUtils.abbreviate(" <", 0, 0, " <")

# Test 58
# --- translated method: test58 ---
string0 = WordUtils.abbreviate("", 464, 464, "q'xf-u>[")

# Test 12316
# --- translated method: test12316 ---
charArray0 = new char[4]
charArray0[0] = '+'
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate("l30?sFn)\"G/40v/3j", 3, 3, "l30?sFn)\"G/40v/3j")
string2 = ""
string3 = WordUtils.abbreviate("l30?sFn)\"G/40v/3j", 3, (-468), "l30l30?sFn)\"G/40v/3j")

# Test 38
# --- translated method: test38_dup1 ---
string0 = WordUtils.abbreviate("", 1028, 1028, "")

# Test 84
# --- translated method: test84 ---
string0 = WordUtils.abbreviate("!}-2$Z_^]!", 0, 0, JObject(None, JClass("java.lang.String")))
string1 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), 0, 0, "[Defects4J_BugReport_Violation]")
string2 = WordUtils.capitalize(JObject(None, JClass("java.lang.String")), (char[]) None)
string3 = WordUtils.initials("java.vm.specification.name", (char[]) None)
string4 = WordUtils.wrap("9rqhb%[crollF/1@", 0)
string5 = WordUtils.swapCase("=Veb!|I^Hydzr")
string6 = WordUtils.initials("mES)K~>U&f>*Mn")
string7 = WordUtils.abbreviate("9rqhb%[crollF/1@", 0, 1779, "=vEB!|i^hYDZR")

# Test 36898
# --- translated method: test36898 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")

# Test 2222
# --- translated method: test2222 ---
charArray0 = new char[6]
charArray0[0] = 'm'
charArray0[2] = 'g'
charArray0[3] = 'p'
charArray0[4] = '~'
charArray0[5] = '8'
string0 = WordUtils.uncapitalize(JObject(None, JClass("java.lang.String")), charArray0)
string1 = WordUtils.wrap(JObject(None, JClass("java.lang.String")), (-1))
string2 = WordUtils.uncapitalize(JObject(None, JClass("java.lang.String")), charArray0)
string3 = WordUtils.initials(JObject(None, JClass("java.lang.String")))
int0 = 2565
string4 = WordUtils.abbreviate("", 2565, 4, "")

# Test 1638
# --- translated method: test1638 ---
string0 = WordUtils.wrap(" )", 0)
string1 = WordUtils.uncapitalize("", (char[]) None)
wordUtils0 = WordUtils()
string2 = WordUtils.capitalize("java.runtime.name", (char[]) None)
string3 = WordUtils.abbreviate("", 0, 0, "java.runtime.version")

# Test 3272
# --- translated method: test3272 ---
charArray0 = new char[4]
charArray0[0] = '+'
string0 = "2xj J*#i!.+%dN0=a>"
string1 = WordUtils.abbreviate("", 0, 0, "2xj J*#i!.+%dN0=a>")
string2 = WordUtils.initials("< b[$J:^l:WD/MnN", charArray0)
string3 = WordUtils.abbreviate("", 4456, 4456, "")

# Test 311
# --- translated method: test311_dup1 ---
int0 = 0
string0 = WordUtils.wrap("", 0)
string1 = WordUtils.abbreviate_orig("", 0, 0, "")
wordUtils0 = WordUtils()
charArray0 = new char[4]
charArray0[0] = '%'
charArray0[1] = 'W'
charArray0[2] = 'I'
charArray0[3] = 'I'
string2 = WordUtils.initials("gIjpXbr8", charArray0)
string3 = WordUtils.abbreviate("", (-1), 0, "")

# Test 16896
# --- translated method: test16896 ---
string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j")
wordUtils0 = WordUtils()
string1 = WordUtils.swapCase(" ")
charArray0 = new char[3]
charArray0[0] = 'o'
string2 = WordUtils.uncapitalize("")
string3 = WordUtils.capitalize("", charArray0)
string4 = WordUtils.abbreviate(" ", (-1), (-1), ".&lE")

# Test 2115
# --- translated method: test2115 ---
string0 = WordUtils.abbreviate_orig("", (-1561), (-1561), "")
string1 = WordUtils.abbreviate("", 573, (-1561), "")

# Test 20456
# --- translated method: test20456 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")

# Test 2712
# --- translated method: test2712 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = ''
string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j")
int0 = (-6431)
int1 = 1580
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 1580
WordUtils.abbreviate_orig("lt!% IbRLu0SnKT(*m", 1580, (-6431), "lt!% IbRLu0SnKT(*m")
} catch(Throwable t) {
verifyOracleException(t)

# Test 370
# --- translated method: test370 ---
string0 = WordUtils.uncapitalize("")
charArray0 = new char[5]
charArray0[0] = 'g'
charArray0[1] = 'j'
int0 = 64
string1 = WordUtils.abbreviate("", 64, 64, "Qrx!l<GS_2z,>3'oM")

# Test 88
# --- translated method: test88 ---
string0 = "9$k\\ 6`@N)|G<L.23"
string1 = WordUtils.uncapitalize("9$k 6`@N)|G<L.23")
string2 = WordUtils.abbreviate("9$k 6`@N)|G<L.23", 4, 2260, "defects4j.instrumentation.enabled")

# Test 86
# --- translated method: test86 ---
string0 = "@6"
string1 = WordUtils.uncapitalize("@6")
string2 = WordUtils.initials("@6")
string3 = "u:rc8'I7"
charArray0 = new char[0]
string4 = WordUtils.uncapitalize("u:rc8'I7", charArray0)
string5 = WordUtils.swapCase("u:rc8'I7")
string6 = WordUtils.capitalize("")
string7 = WordUtils.abbreviate("", 4020, (-3093), "")

# Test 24348
# --- translated method: test24348 ---
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")

# Test 11117
# --- translated method: test11117 ---
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")

# Test 9318
# --- translated method: test9318 ---
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")

# Test 2213
# --- translated method: test2213 ---
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")

# Test 1545
# --- translated method: test1545 ---
charArray0 = new char[4]
string0 = WordUtils.abbreviate_orig("Windows NT", (-233), 2, "Windows NT")
string1 = WordUtils.swapCase(" ")
string2 = WordUtils.uncapitalize(JObject(None, JClass("java.lang.String")))
string3 = WordUtils.initials("7m=b", charArray0)
string4 = WordUtils.capitalizeFully("1cFyhJ", charArray0)
string5 = WordUtils.wrap("Minimum abbreviation width is 4", 608)
string6 = WordUtils.capitalizeFully("[Defects4J_BugReport_Violation]")
string7 = WordUtils.abbreviate("#K_@^ KKp#`26hA(Dvx", (-490), 729, " ")

# Test 254
# --- translated method: test254 ---
charArray0 = new char[8]
int0 = 39
string0 = WordUtils.wrap("java.awt.headless", 39, "Windows 9", True)
int1 = 1203
int2 = 145
string1 = WordUtils.abbreviate("", 1203, 145, JObject(None, JClass("java.lang.String")))

# Test 30724
# --- translated method: test30724 ---
charArray0 = new char[5]
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")

# Test 9224
# --- translated method: test9224 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate("", 4, 4, "")

# Test 8397
# --- translated method: test8397 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")

# Test 2153
# --- translated method: test2153 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")

# Test 795
# --- translated method: test795 ---
string0 = WordUtils.wrap("->#-", (-2378), " ", False)
string1 = WordUtils.wrap("->#-", (-2378))
string2 = WordUtils.capitalize(" ")
string3 = WordUtils.abbreviate(" ", (-2378), 2, "")
string4 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), 1960, (-2378), "->#-")

# Test 2376
# --- translated method: test2376 ---
string0 = WordUtils.swapCase("defects4j.instrumentation.enabled")
string1 = WordUtils.uncapitalize("DEFECTS4J.INSTRUMENTATION.ENABLED")
string2 = WordUtils.abbreviate("v1i~64+wwo~X4", 13, 351, "defects4j.instrumentation.enabled")

# Test 1432
# --- translated method: test1432 ---
string0 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), 0, 0, JObject(None, JClass("java.lang.String")))
string1 = WordUtils.uncapitalize(JObject(None, JClass("java.lang.String")))
string2 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), 0, 0, "java.vendor.url")
string3 = WordUtils.swapCase("[")
string4 = WordUtils.capitalize(JObject(None, JClass("java.lang.String")))
charArray0 = new char[5]
string5 = WordUtils.initials(JObject(None, JClass("java.lang.String")))
string6 = WordUtils.capitalizeFully("", charArray0)
string7 = WordUtils.initials(JObject(None, JClass("java.lang.String")))
string8 = WordUtils.uncapitalize(JObject(None, JClass("java.lang.String")), charArray0)
string9 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), 5, 0, JObject(None, JClass("java.lang.String")))

# Test 4931
# --- translated method: test4931 ---
string0 = WordUtils.swapCase("")
string1 = "5.0"
string2 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), (-1), (-2168), "5.0")

# Test 3167
# --- translated method: test3167 ---
string0 = WordUtils.initials("1TJ-CBV;K")
charArray0 = new char[4]
charArray0[0] = 'J'
charArray0[1] = 'p'
charArray0[2] = 'q'
string1 = WordUtils.abbreviate("Cannot pad a negative amount: ", 7, 7, "R;;-q2c/vJlkW")

# Test 80
# --- translated method: test80 ---
string0 = WordUtils.initials("gL.98xG+`SsRp;FT", (char[]) None)
string1 = WordUtils.abbreviate_orig(" ", (-1), (-1), "")
string2 = WordUtils.wrap("[Defects4J_BugReport_Violation]", 0, "vL3|", False)
string3 = WordUtils.abbreviate("", 0, 531, "")

# Test 28
# --- translated method: test28 ---
string0 = WordUtils.abbreviate("Gz1T)", 0, (-898), "")

# Test 1950
# --- translated method: test1950 ---
string0 = WordUtils.initials(" ")
string1 = WordUtils.capitalizeFully("")
int0 = (-1003)
string2 = WordUtils.wrap("java.runtime.name", (-1003))
charArray0 = new char[9]
charArray0[0] = 'x'
charArray0[1] = '('
charArray0[2] = 'r'
charArray0[3] = 'B'
charArray0[4] = 'C'
charArray0[5] = 'E'
charArray0[6] = 'F'
charArray0[7] = 'F'
charArray0[8] = 'j'
string3 = WordUtils.capitalizeFully("java.runtime.name", charArray0)
string4 = WordUtils.capitalize(JObject(None, JClass("java.lang.String")))
string5 = WordUtils.abbreviate_orig("1.1", (-1003), 21, "#9y|Ix6]%`gRV^")
string6 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), (-4789), (-1870), "java.runtime.name")

# Test 3583
# --- translated method: test3583 ---
string0 = WordUtils.abbreviate_orig("", 1992, 1992, "org.apache.commons.lang.WordUtils")
string1 = WordUtils.initials("")
string2 = WordUtils.initials("")
boolean0 = False
string3 = WordUtils.wrap("", 1992, "", False)
charArray0 = new char[0]
string4 = WordUtils.capitalizeFully("", charArray0)
string5 = WordUtils.initials("", charArray0)
string6 = "SunOS"
string7 = WordUtils.capitalizeFully("SunOS", (char[]) None)
string8 = ")A"
string9 = WordUtils.capitalize(")A")
int0 = 12
string10 = WordUtils.abbreviate_orig("", 21, 12, "")
string11 = WordUtils.abbreviate(")A", 2, (-2967), "")

# Test 3286
# --- translated method: test3286 ---
string0 = WordUtils.wrap("Linux", 0, "", False)
string1 = WordUtils.abbreviate("", 5, 0, "Linux")
