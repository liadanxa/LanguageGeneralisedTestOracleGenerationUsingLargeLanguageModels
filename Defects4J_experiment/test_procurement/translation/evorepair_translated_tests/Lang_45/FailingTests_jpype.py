# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_45\FailingTests.java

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

# Test 15821
# --- translated method: test15821 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = '+'
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")

# Test 15685
# --- translated method: test15685 ---
charArray0 = new char[4]
charArray0[1] = ''
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 4230, (-468), "v/3j")

# Test 15229
# --- translated method: test15229 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = '\u0092'
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")

# Test 14988
# --- translated method: test14988 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = ''
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("m1)r<", 948, 3406, "")

# Test 13877
# --- translated method: test13877 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = ''
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")

# Test 11953
# --- translated method: test11953 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = ''
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 4230, (-468), "v/3j")

# Test 10212
# --- translated method: test10212 ---
charArray0 = new char[5]
charArray0[1] = '\u0000'
string0 = WordUtils.capitalizeFully("2%+(zP^")
string1 = WordUtils.abbreviate("", 2883, 1860, "")
string2 = WordUtils.abbreviate_orig(" ", (-967), 0, "java.endorsed.dirs")
string3 = WordUtils.capitalize("", charArray0)
string4 = WordUtils.capitalize("2%+(zP^")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("org.apache.commons.lang.WordUtils", 1860, 1860, "=L<[0")

# Test 15385
# --- translated method: test15385 ---
charArray0 = new char[4]
string0 = WordUtils.abbreviate("eptD4#0}1&7D cEPd", 13, (-2), "l30?<Fn;\"G/40 \u0000T")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", 1315, 693, "l30?<Fn;\"G/40 \u0000T")

# Test 9671
# --- translated method: test9671 ---
string0 = WordUtils.abbreviate_orig("kbxEIN-", 1, 1, "T_9+")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("kbxEIN-", 28, 28, "T_9+")

# Test 16552
# --- translated method: test16552 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate(" ", 10, 10, " ")

# Test 16335
# --- translated method: test16335 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-1609), 75, "")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 32, 75, "Z,@=]syY^&ec")

# Test 1328
# --- translated method: test1328 ---
int0 = 0
string0 = WordUtils.wrap(" ", 0, " ", True)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -379
WordUtils.abbreviate(" ", (-379), (-379), " ")

# Test 54
# --- translated method: test54 ---
string0 = WordUtils.wrap("", 2455)
string1 = WordUtils.uncapitalize("AP$^>F24'")
string2 = WordUtils.abbreviate_orig("aP$^>F24'", 0, 0, "AP$^>F24'")
string3 = WordUtils.abbreviate_orig("HP-UX", 0, 0, "x(Ft]kW")
string4 = WordUtils.capitalize("HP-UX")
string5 = WordUtils.wrap("", 0)
string6 = WordUtils.wrap("", 2, "5;E,cBpFl.(5Br|J%!", True)
string7 = WordUtils.uncapitalize("OUSdgVGYE|8a^o,sD:`")
string8 = WordUtils.wrap("aP$^>F24'", (-892))
string9 = WordUtils.wrap("", 0)
string10 = WordUtils.capitalize("x(Ft]kW")
string11 = WordUtils.uncapitalize("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("java.version", 2455, 0, "x(Ft]kW")

# Test 38
# --- translated method: test38 ---
int0 = 0
string0 = WordUtils.wrap(" ", 0, " ", True)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -379
WordUtils.abbreviate(" ", (-379), (-2724), " ")

# Test 2
# --- translated method: test2 ---
charArray0 = new char[5]
charArray0[0] = 'n'
charArray0[1] = 'a'
charArray0[2] = ']'
charArray0[3] = 'J'
charArray0[4] = '('
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate_orig("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1")

# Test 16
# --- translated method: test16 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("kbIN-", 2888, 2888, "kbIN-")

# Test 311
# --- translated method: test311 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("kbxEIN-", 2883, 2883, "kbxEIN-")

# Test 16
# --- translated method: test16 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("kbIN-", 2888, 2888, "kbIN-")

# Test 311
# --- translated method: test311 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("kbxEIN-", 2883, 2883, "kbxEIN-")

# Test 20173
# --- translated method: test20173 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
wordUtils0 = WordUtils()
string1 = WordUtils.abbreviate("Minimum abbreviation width with offset is 7", 15, 113, "l30?sFn)\"G/40v/3j")
string2 = WordUtils.swapCase("l30?sFn)\"G/40v/3j")
string3 = WordUtils.initials("4z8M&w}lKGb[")
charArray0 = new char[7]
string4 = WordUtils.uncapitalize("", charArray0)
string5 = WordUtils.capitalize(")c-yN<Qi|2", charArray0)
string6 = WordUtils.abbreviate_orig("", 1627, 14, "-v$(C!c4 6)XM(@VE")
string7 = WordUtils.initials("")
string8 = WordUtils.uncapitalize(")c-yN<Qi|2", charArray0)
string9 = WordUtils.wrap("1.6", (-1917), "", False)
string10 = WordUtils.initials("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("-hx~", 16, 11, "")

# Test 19810
# --- translated method: test19810 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")

# Test 20011
# --- translated method: test20011 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")

# Test 19692
# --- translated method: test19692 ---
charArray0 = new char[8]
charArray0[0] = '+'
string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("{ ?05iJ5", '+', '+', "eptD4#0}1&7Dv/3j")

# Test 24
# --- translated method: test24 ---
charArray0 = new char[5]
charArray0[0] = 'n'
charArray0[1] = 'a'
charArray0[2] = ']'
charArray0[3] = 'J'
charArray0[4] = '('
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate_orig("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1")

# Test 3
# --- translated method: test3 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = '+'
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")

# Test 1849
# --- translated method: test1849 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 4230, (-468), "v/3j")

# Test 26812
# --- translated method: test26812 ---
string0 = WordUtils.capitalizeFully("")
string1 = WordUtils.capitalizeFully(" ")
string2 = WordUtils.abbreviate_orig(" ", 0, 0, "")
string3 = WordUtils.abbreviate_orig("", 0, 0, " ")
string4 = WordUtils.abbreviate_orig("", 0, 0, " ")
string5 = WordUtils.abbreviate_orig(" ", (-13), 2, "0|Ki5")
string6 = WordUtils.capitalize("")
string7 = WordUtils.capitalizeFully("")
string8 = WordUtils.abbreviate("", (-1), (-205), "8*WpcYl jXcu=4b1(")
string9 = WordUtils.wrap("", 32, "", True)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("@'N6efuByd1", 256, (-2391), "")

# Test 26721
# --- translated method: test26721 ---
string0 = WordUtils.capitalizeFully("")
string1 = WordUtils.capitalizeFully(" ")
string2 = WordUtils.abbreviate_orig(" ", 0, 0, "")
string3 = WordUtils.abbreviate("", 14, 2, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate(" ", 2, 14, "")

# Test 26701
# --- translated method: test26701 ---
string0 = WordUtils.capitalizeFully("")
string1 = WordUtils.capitalizeFully(" ")
string2 = WordUtils.abbreviate_orig(" ", 0, 0, "")
string3 = WordUtils.abbreviate_orig("", 0, (-2123), " ")
string4 = WordUtils.abbreviate_orig("", (-2123), 0, " ")
string5 = WordUtils.initials("")
string6 = WordUtils.abbreviate("", (-2123), (-2123), "line.separator")
string7 = WordUtils.capitalize("")
string8 = WordUtils.capitalizeFully("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v.J", 51, 0, " ")

# Test 26695
# --- translated method: test26695 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate_orig("defects4j.instrumentation.enabled", (-1), 256, "iFC")
string2 = WordUtils.wrap("CD", 5)
string3 = WordUtils.abbreviate("", 1152, 1152, "CD")
string4 = WordUtils.abbreviate_orig("", (-1), 1924, "D3aY&")
wordUtils0 = WordUtils()
charArray0 = new char[0]
string5 = WordUtils.initials("", charArray0)
string6 = WordUtils.capitalizeFully(JObject(None, JClass("java.lang.String")))
charArray1 = new char[3]
charArray1[0] = 'Y'
charArray1[1] = '!'
charArray1[2] = 'a'
string7 = WordUtils.capitalizeFully("", charArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("l30?sFn)\"G/40v/3j", 4310, 1307, "")

# Test 26266
# --- translated method: test26266 ---
string0 = WordUtils.capitalizeFully("")
string1 = WordUtils.capitalizeFully(" ")
string2 = WordUtils.abbreviate_orig(" ", 0, 0, "")
string3 = WordUtils.abbreviate_orig("", 0, (-2123), " ")
string4 = WordUtils.initials("")
string5 = WordUtils.wrap("[", 0, "", False)
string6 = WordUtils.capitalize("org.apache.commons.lang.WordUtils")
string7 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), 48, 16, "")
string8 = WordUtils.capitalize("")
string9 = WordUtils.capitalizeFully("")
string10 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), 0, 51, "")
string11 = WordUtils.wrap("java.specification.name", 11, "4Gw", False)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("java.runtime.version", 48, (-2123), " ")

# Test 21158
# --- translated method: test21158 ---
string0 = WordUtils.capitalizeFully("")
charArray0 = new char[6]
string1 = WordUtils.capitalizeFully(" ")
string2 = WordUtils.abbreviate_orig(" ", 0, 0, "")
string3 = WordUtils.abbreviate_orig("", 0, (-2123), " ")
string4 = WordUtils.abbreviate_orig("", (-2123), 0, " ")
string5 = WordUtils.abbreviate_orig("", (-797), 0, "")
string6 = WordUtils.abbreviate_orig("NP_O#vu)zLp", (-2123), 2, "")
string7 = WordUtils.initials("")
string8 = WordUtils.abbreviate_orig("", 1, (-2013), "[")
string9 = WordUtils.swapCase(" ")
string10 = WordUtils.initials("", charArray0)
string11 = WordUtils.abbreviate("NP_O#vu)zLp", 0, (-1), "%")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("java.vm.name", 88, 731, "")

# Test 18901
# --- translated method: test18901 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate_orig("defects4j.instrumentation.enabled", (-1), 256, "iF51")
string2 = WordUtils.abbreviate("", 256, 5, "defects4j.instrumentation.enabled")
string3 = WordUtils.abbreviate("", 1152, 1152, "")
string4 = WordUtils.abbreviate(" ", (-1), (-1), "")
string5 = WordUtils.capitalize("")
string6 = WordUtils.capitalizeFully("iF51")
string7 = WordUtils.abbreviate_orig("If51", (-1), (-1), "")
string8 = WordUtils.abbreviate("", (-439), 913, "If51")
string9 = WordUtils.wrap("", 5, "If51", False)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("1.6", 5, (-1), "Q16[")

# Test 18878
# --- translated method: test18878 ---
string0 = WordUtils.capitalizeFully("")
string1 = WordUtils.capitalizeFully(" ")
string2 = WordUtils.abbreviate_orig(" ", 0, 0, "")
string3 = WordUtils.abbreviate_orig("", 37, (-2123), " ")
string4 = WordUtils.abbreviate_orig("", (-2123), 37, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate(" ", 1065, 1203, "")

# Test 470
# --- translated method: test470 ---
charArray0 = new char[2]
charArray0[0] = '>'
charArray0[1] = '>'
string0 = WordUtils.capitalizeFully("Irix", charArray0)
wordUtils0 = WordUtils()
string1 = WordUtils.capitalizeFully(JObject(None, JClass("java.lang.String")), charArray0)
string2 = WordUtils.initials(JObject(None, JClass("java.lang.String")), (char[]) None)
string3 = WordUtils.abbreviate_orig("Irix", 0, 0, "U,M00H=p!y,2?%6[At")
string4 = WordUtils.wrap("cj+o%]P9|* w ", 1492, "Irix", True)
string5 = WordUtils.capitalizeFully("Irix", charArray0)
string6 = WordUtils.capitalize("Irix", charArray0)
string7 = WordUtils.abbreviate("cj+o%]P9|* w ", 2, (-1061), JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("U,M00H=p!y,2?%6[At", 1492, 1492, "WsL73Y!C+r;")

# Test 274
# --- translated method: test274 ---
charArray0 = new char[4]
string0 = WordUtils.capitalizeFully("", charArray0)
string1 = WordUtils.wrap("", 145)
charArray1 = new char[9]
charArray1[0] = 'K'
charArray1[1] = 'y'
charArray1[2] = '-'
charArray1[3] = 'y'
charArray1[4] = '`'
charArray1[5] = 'S'
charArray1[6] = 'S'
charArray1[7] = 'y'
charArray1[8] = 'S'
string2 = WordUtils.initials(JObject(None, JClass("java.lang.String")), charArray1)
string3 = WordUtils.swapCase("")
string4 = WordUtils.initials("6NIn-8YtVc^e:v7 L", charArray1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("^I7pqpSx{JZ$r-C", 145, (-1), JObject(None, JClass("java.lang.String")))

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
string5 = WordUtils.capitalizeFully("OS.VERSION")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 31
WordUtils.abbreviate_orig("F&.[/<aJk_R-&Fb", 31, (-3012), "[Defects4J_BugReport_Violaion]")
} catch(Throwable t) {
verifyOracleException(t)

# Test 44
# --- translated method: test44 ---
charArray0 = new char[2]
charArray0[0] = 'T'
charArray0[1] = '\"'
string0 = WordUtils.initials("qqNFJ{k;R", charArray0)
string1 = WordUtils.capitalizeFully("q")
string2 = WordUtils.swapCase("_(;Yf5")
string3 = WordUtils.uncapitalize("Q", charArray0)
string4 = WordUtils.abbreviate("", 2, (-3012), "")
string5 = WordUtils.capitalizeFully("java.vm.name")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1932
WordUtils.abbreviate_orig("#ZZE7{Yryd", (-1932), (-1932), "F&.[/<aJk_R-&Fb")
} catch(Throwable t) {
verifyOracleException(t)

# Test 24
# --- translated method: test24 ---
charArray0 = new char[5]
charArray0[0] = 'n'
charArray0[1] = 'a'
charArray0[2] = ']'
charArray0[3] = 'J'
charArray0[4] = '('
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate_orig("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1")

# Test 18
# --- translated method: test18 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = ''
string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j")
wordUtils0 = WordUtils()
string1 = WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 4, 1453, "org.apache.commons.lang.WordUtils")
string2 = WordUtils.initials("eptD4#0}1&7Dv/3j", charArray0)
string3 = WordUtils.swapCase(JObject(None, JClass("java.lang.String")))
string4 = WordUtils.abbreviate_orig("java.endorsed.dirs", 4, 4, "java.endorsed.dirs")
string5 = WordUtils.capitalize("eptD4#0}1&7Dv/3j", charArray0)
string6 = WordUtils.initials("EptD4#0}1&7Dv/3j")
string7 = WordUtils.abbreviate_orig("javajava.endorsed.dirs", (-967), 4, "java.endorsed.dirs")
string8 = WordUtils.capitalize(" ", charArray0)
string9 = WordUtils.capitalize("javajava.endorsed.dirs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate(" ", 64, (-2943), "javajava.endorsed.dirs")

# Test 44
# --- translated method: test44 ---
charArray0 = new char[2]
charArray0[0] = 'T'
charArray0[1] = '\"'
string0 = WordUtils.initials("qqNFJ{k;R", charArray0)
string1 = WordUtils.capitalizeFully("q")
string2 = WordUtils.swapCase("_(;Yf5")
string3 = WordUtils.uncapitalize("Q", charArray0)
string4 = WordUtils.abbreviate("", 2, (-3012), "")
string5 = WordUtils.capitalizeFully("java.vm.name")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1932
WordUtils.abbreviate_orig("#ZZE7{Yryd", (-1932), (-1932), "F&.[/<aJk_R-&Fb")
} catch(Throwable t) {
verifyOracleException(t)

# Test 24
# --- translated method: test24 ---
charArray0 = new char[5]
charArray0[0] = 'n'
charArray0[1] = 'a'
charArray0[2] = ']'
charArray0[3] = 'J'
charArray0[4] = '('
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate_orig("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1")

# Test 24
# --- translated method: test24_dup1 ---
charArray0 = new char[5]
charArray0[0] = 'n'
charArray0[1] = 'a'
charArray0[2] = ']'
charArray0[3] = 'J'
charArray0[4] = '('
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate_orig("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1")

# Test 3
# --- translated method: test3_dup1 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = '+'
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")

# Test 19622
# --- translated method: test19622 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = '+'
string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j")
wordUtils0 = WordUtils()
wordUtils1 = WordUtils()
string1 = WordUtils.wrap("YejBzj]Ay$ferF[7", 111)
string2 = WordUtils.wrap("w@_U0t2vWAQ'u4P_.", 390, "ssQWaM6wI", True)
string3 = WordUtils.abbreviate_orig("", 4, 4, "")
string4 = WordUtils.abbreviate_orig("", 182, 6, "")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("java.vendor.url", 182, 4, "")

# Test 20278
# --- translated method: test20278 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate("", 1245, 64, "l30?sFn)\"G/40v/3j")
string2 = WordUtils.abbreviate_orig("`^%HlE[", 2, 1245, "4.9")
string3 = WordUtils.swapCase("`^%HlE[")
string4 = WordUtils.capitalizeFully("`^%hLe[")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("`^%HlE[", 1195, 1195, "`^%HlE[")

# Test 20230
# --- translated method: test20230 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate("", 1245, 64, "l30?sFn)\"G/40v/3j")
charArray0 = new char[7]
charArray0[0] = '$'
charArray0[1] = 'j'
charArray0[2] = 'j'
charArray0[3] = '$'
charArray0[4] = '3'
charArray0[5] = 'j'
charArray0[6] = '7'
string2 = WordUtils.initials("", charArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("l30?sFn)\"G/40v/3j", 1245, 2, "k ohx5h?#1-\"Xq")

# Test 20035
# --- translated method: test20035 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate_orig("", 0, 1178, "|;-e?lw+\"2%\"?6yNyQ")
string2 = WordUtils.swapCase("")
string3 = WordUtils.uncapitalize("")
string4 = WordUtils.initials("", (char[]) None)
string5 = WordUtils.wrap("", 0)
string6 = WordUtils.capitalize("", (char[]) None)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("jr", 1178, 2, "")

# Test 19924
# --- translated method: test19924 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate("", 43, 64, "l30?sFn)\"G/40v/3j")
string2 = WordUtils.abbreviate_orig("`^%HlE[", 2, 43, "4.9")
string3 = WordUtils.swapCase("`^%HlE[")
string4 = WordUtils.capitalizeFully("`^%hLe[")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("`^%HlE[", 1195, 55, "`^%HlE[")

# Test 19824
# --- translated method: test19824 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate_orig("", 0, 1178, "|;-e?lw+\"2%\"?6yNyQ")
string2 = WordUtils.swapCase("")
string3 = WordUtils.uncapitalize("")
string4 = WordUtils.initials("", (char[]) None)
string5 = WordUtils.wrap("", 0)
string6 = WordUtils.capitalize("", (char[]) None)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("jr", 4, 2, "")

# Test 19826
# --- translated method: test19826 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate("", 1245, 64, "l30?sFn)\"G/40v/3j")
string2 = WordUtils.abbreviate_orig("`^%HlE[", 2, 1245, "`^%HlE[")
string3 = WordUtils.swapCase("`^%HlE[")
string4 = WordUtils.capitalizeFully("`^%hLe[")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("`^%HlE[", 1195, 55, "`^%HlE[")

# Test 3056
# --- translated method: test3056 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate("", 1245, 64, "l30?sFn)\"G/40v/3j")
string2 = WordUtils.abbreviate_orig("`^%HlE[", 2, 1245, "4.9")
string3 = WordUtils.swapCase("`^%HlE[")
string4 = WordUtils.capitalizeFully("`^%hLe[")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("`^%HlE[", 1195, 55, "`^%HlE[")

# Test 3886
# --- translated method: test3886 ---
int0 = (-343)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -343
WordUtils.abbreviate("?(:IyT3 lCc#,]", (-343), (-343), "?(:IyT3 lCc#,]")

# Test 104
# --- translated method: test104 ---
string0 = WordUtils.swapCase("}%uJ&I{+3k%t")
string1 = WordUtils.wrap("user.name", 2, "}%uJ&I{+3k%t", True)
string2 = WordUtils.capitalize("!!dGEnX1X7")
charArray0 = new char[4]
char0 = '+'
charArray0[0] = '+'
char1 = '\\'
charArray0[1] = '\\'
charArray0[2] = '+'
char2 = '0'
charArray0[3] = '0'
string3 = WordUtils.uncapitalize("}%Uj&i{+3K%T", charArray0)
string4 = WordUtils.capitalize("")
wordUtils0 = WordUtils()
string5 = WordUtils.capitalizeFully("@qv'n*nLL")
string6 = WordUtils.uncapitalize("}%Uj&i{+3K%T", charArray0)
string7 = WordUtils.capitalizeFully("", charArray0)
string8 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), (-2217), 2, "user.name")
string9 = WordUtils.uncapitalize("GN/+;")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -2217
WordUtils.abbreviate("GN/+;", (-2217), (-2217), "AIX")

# Test 24
# --- translated method: test24_dup2 ---
charArray0 = new char[5]
charArray0[0] = 'n'
charArray0[1] = 'a'
charArray0[2] = ']'
charArray0[3] = 'J'
charArray0[4] = '('
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate_orig("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1")

# Test 3
# --- translated method: test3_dup2 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = '+'
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")

# Test 27162
# --- translated method: test27162 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate_orig(" ", (-1), (-1), "woT=/I")
string2 = WordUtils.abbreviate_orig("woT=/I", (-1), (-1), "")
charArray0 = new char[0]
string3 = WordUtils.initials("woT=/I", charArray0)
string4 = WordUtils.abbreviate_orig("", 598, (-1), JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("@T$B|f5", 598, (-1), "")

# Test 24253
# --- translated method: test24253 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate_orig(" ", (-1), 53, "woT=/9I")
string2 = WordUtils.initials(" ")
string3 = WordUtils.abbreviate("", 53, 5, "woT=/9I")
charArray0 = new char[9]
charArray0[0] = 'l'
charArray0[1] = 'r'
string4 = WordUtils.capitalize("#(i6", charArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("woT=/9I", 53, (-251), "defects4j.instrumentation.enabled")

# Test 23192
# --- translated method: test23192 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate_orig(" ", (-1), (-1), "woT=/I")
string2 = WordUtils.abbreviate_orig("", (-1), (-312), "")
charArray0 = new char[0]
string3 = WordUtils.initials("", charArray0)
string4 = WordUtils.abbreviate("", (-1), (-312), "")
string5 = WordUtils.uncapitalize("l30?sFn)\"G/40v/3j")
string6 = WordUtils.swapCase("Hg-36BXl")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("!CW", 983, 4, "<?Nc")

# Test 19345
# --- translated method: test19345 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate_orig(" ", (-1), 21, "woT=/9I")
string2 = WordUtils.initials(" ")
string3 = WordUtils.initials("woT=/9I")
string4 = WordUtils.abbreviate("", 21, (-1), "l30?sFn)\"G/40v/3j")
string5 = WordUtils.capitalize("woT=/9I")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("9c@)", 2776, (-1), "w")

# Test 19157
# --- translated method: test19157 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate_orig(" ", (-1), 21, "woT=/9I")
string2 = WordUtils.initials(" ")
string3 = WordUtils.abbreviate("", 21, 5, "woT=/9I")
string4 = WordUtils.capitalize("<z^/XdK")
charArray0 = new char[3]
charArray0[0] = 'j'
charArray0[1] = 'r'
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("4.9", 21, 2, "9c@)")

# Test 18998
# --- translated method: test18998 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate_orig(" ", (-1), 21, "woT=/9I")
string2 = WordUtils.initials(" ")
string3 = WordUtils.abbreviate("", 21, 5, "woT=/9I")
string4 = WordUtils.capitalize("<z^/XdK")
string5 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), 2, (-1), "")
string6 = WordUtils.capitalize("")
string7 = WordUtils.abbreviate("woT=/9I", 5, 1953, JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate(" ", 1953, 25, "java.specification.name")

# Test 18964
# --- translated method: test18964 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate_orig(" ", (-1), (-1), "woT=/I")
string2 = WordUtils.abbreviate_orig("", (-1), (-1090), "woT=/I")
string3 = WordUtils.wrap("", 1)
string4 = WordUtils.abbreviate("woT=/I", 1, 1, "")
string5 = WordUtils.uncapitalize("")
string6 = WordUtils.swapCase("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("<?Nc", 983, 983, "")

# Test 18867
# --- translated method: test18867 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.abbreviate_orig(" ", (-1), 21, "woT=/9I")
string2 = WordUtils.initials(" ")
string3 = WordUtils.abbreviate("", 21, 5, "woT=/9I")
string4 = WordUtils.capitalize("<z^/XdK")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("woT=/9I", 99, (-1), "*e7?xJ1;_{U1+bDh")

# Test 28161
# --- translated method: test28161 ---
charArray0 = new char[10]
charArray0[7] = 'm'
string0 = WordUtils.capitalizeFully(".y7+_~#tCC ", charArray0)
string1 = WordUtils.capitalizeFully(".y7+_~#tcc ")
wordUtils0 = WordUtils()
string2 = ""
string3 = WordUtils.abbreviate_orig(".y7+_~#tcc ", (-708), 36, "")
int0 = 3
string4 = WordUtils.abbreviate_orig("#jX]ys", 3, 3, "#jX]ys")
int1 = 335
string5 = WordUtils.abbreviate_orig("", 32, 32, ".y7+_~#tcc ")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 335
WordUtils.abbreviate_orig("#jX]ys", 335, 'm', "#jX]ys")
} catch(Throwable t) {
verifyOracleException(t)

# Test 22468
# --- translated method: test22468 ---
charArray0 = new char[10]
charArray0[7] = 'm'
string0 = ".y7+_~#tCC "
string1 = WordUtils.capitalizeFully(".y7+_~#tCC ", charArray0)
string2 = WordUtils.capitalizeFully(".y7+_~#tcc ")
wordUtils0 = WordUtils()
string3 = WordUtils.abbreviate_orig(".y7+_~#tcc ", (-708), 36, "")
int0 = 3
string4 = WordUtils.wrap("", JInt('m'))
int1 = 335
string5 = ""
string6 = WordUtils.abbreviate_orig("", 32, 32, ".y7+_~#tcc ")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 335
WordUtils.abbreviate_orig("#jDX]ys", 335, 'm', "#jDX]ys")
} catch(Throwable t) {
verifyOracleException(t)

# Test 22260
# --- translated method: test22260 ---
charArray0 = new char[9]
charArray0[7] = 'm'
string0 = ".y7+_~#tCC "
string1 = WordUtils.capitalizeFully(".y7+_~#tCC ", charArray0)
string2 = WordUtils.capitalizeFully(".y7+_~#tcc ")
wordUtils0 = WordUtils()
string3 = WordUtils.abbreviate_orig(".y7+_~#tcc ", (-708), 36, "")
int0 = 3
string4 = WordUtils.abbreviate_orig("#jX]ys", 3, 3, "#jX]ys")
int1 = 335
string5 = ""
string6 = WordUtils.abbreviate_orig("", 32, 32, ".y7+_~#tcc ")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 335
WordUtils.abbreviate_orig("#jX]ys", 335, 'm', "#jX]ys")
} catch(Throwable t) {
verifyOracleException(t)

# Test 22235
# --- translated method: test22235 ---
charArray0 = new char[10]
charArray0[0] = 'm'
string0 = " "
string1 = WordUtils.capitalizeFully(" ", charArray0)
string2 = WordUtils.capitalizeFully(" ")
wordUtils0 = WordUtils()
string3 = WordUtils.initials(" ")
charArray1 = new char[0]
string4 = WordUtils.uncapitalize("] J&*$y3]Ju\"/-_I/9B", charArray1)
string5 = WordUtils.abbreviate_orig(" ", (-708), 36, "W")
int0 = 3
string6 = WordUtils.abbreviate_orig("] J&*$y3]Ju\"/-_I/9B", 3, 3, "] J&*$y3]Ju\"/-_I/9B")
string7 = "*%UJ(y"
int1 = 335
string8 = ""
string9 = WordUtils.abbreviate_orig("", 32, 32, " ")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 335
WordUtils.abbreviate_orig(" ", 335, 'm', " ")
} catch(Throwable t) {
verifyOracleException(t)

# Test 22227
# --- translated method: test22227 ---
charArray0 = new char[10]
charArray0[7] = 'm'
string0 = ".y7+_~#tCC "
string1 = WordUtils.capitalizeFully(".y7+_~#tCC ", charArray0)
string2 = WordUtils.capitalizeFully(".y7+_~#tcc ")
wordUtils0 = WordUtils()
int0 = (-708)
int1 = 36
string3 = WordUtils.abbreviate_orig(".y7+_~#tcc ", (-708), 36, "")
string4 = WordUtils.abbreviate_orig("#jX]ys", 3, 3, "#jX]ys")
int2 = 32
string5 = WordUtils.abbreviate_orig("", 32, 32, ".y7+_~#tcc ")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 335
WordUtils.abbreviate_orig("#jX]ys", 335, 'm', "#jX]ys")
} catch(Throwable t) {
verifyOracleException(t)

# Test 21961
# --- translated method: test21961 ---
charArray0 = new char[10]
charArray0[7] = 'm'
string0 = ".y7+_~#tCC "
string1 = WordUtils.capitalizeFully(".y7+_~#tCC ", charArray0)
string2 = WordUtils.capitalizeFully(".y7+_~#tcc ")
wordUtils0 = WordUtils()
string3 = WordUtils.abbreviate_orig(".y7+_~#tcc ", (-708), 36, "")
int0 = 3
string4 = WordUtils.abbreviate_orig("#jX]ys", 3, 3, "#jX]ys")
int1 = 335
string5 = ""
string6 = WordUtils.abbreviate_orig("", 32, 32, ".y7+_~#tcc ")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 335
WordUtils.abbreviate_orig("#jX]ys", 335, 'm', "#jX]ys")
} catch(Throwable t) {
verifyOracleException(t)

# Test 27073
# --- translated method: test27073 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")

# Test 27073
# --- translated method: test27073 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")

# Test 712
# --- translated method: test712 ---
string0 = WordUtils.wrap("", 2455)
string1 = WordUtils.uncapitalize("AP$^>F24'")
string2 = WordUtils.abbreviate_orig("aP$^>F24'", 0, 0, "AP$^>F24'")
string3 = WordUtils.abbreviate("aP$^>F24'", 2, (-1), "WiwSV>)(\u0007:i@5xrt")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("AP$^>F24'", 110, 1072, JObject(None, JClass("java.lang.String")))

# Test 32
# --- translated method: test32_dup1 ---
string0 = WordUtils.initials("")
charArray0 = new char[1]
charArray0[0] = '4'
string1 = WordUtils.capitalizeFully("", charArray0)
string2 = WordUtils.capitalize("Tkw!C", charArray0)
string3 = WordUtils.initials("Tkw!C")
string4 = WordUtils.wrap("", 0)
string5 = WordUtils.wrap("", 1902, "", True)
string6 = WordUtils.abbreviate("h+jDs 2woT+9g|'rkk{", 0, 0, "Tkw!C")
string7 = WordUtils.capitalize("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("vPN>GZ5PHvL0", 1902, 0, "h+jDs 2woT+9g|'rkk{")

# Test 24
# --- translated method: test24 ---
charArray0 = new char[5]
charArray0[0] = 'n'
charArray0[1] = 'a'
charArray0[2] = ']'
charArray0[3] = 'J'
charArray0[4] = '('
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate_orig("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1")

# Test 24
# --- translated method: test24_dup3 ---
charArray0 = new char[5]
charArray0[0] = 'n'
charArray0[1] = 'a'
charArray0[2] = ']'
charArray0[3] = 'J'
charArray0[4] = '('
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate_orig("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1")

# Test 3
# --- translated method: test3_dup3 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = '+'
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")

# Test 743
# --- translated method: test743 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")

# Test 2829
# --- translated method: test2829 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = "}k./N4>)At^CL\\2WR"
wordUtils0 = WordUtils()
int0 = (-258)
string2 = "`,"
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -258
WordUtils.abbreviate("l30?sFn)\"G/40v/3j", (-258), (-258), "`,")

# Test 2331
# --- translated method: test2331 ---
charArray0 = new char[4]
charArray0[1] = ''
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
int0 = (-399)
string1 = WordUtils.initials("l30?sFn)\"G/40v/3j", charArray0)
string2 = WordUtils.initials("l30?sFn)\"G/40v/3j")
int1 = (-2438)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -399
WordUtils.abbreviate("l", (-399), (-2438), "Windows")

# Test 4585
# --- translated method: test4585 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")

# Test 5684
# --- translated method: test5684 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40v/3j")

# Test 794
# --- translated method: test794 ---
charArray0 = new char[7]
charArray0[0] = 't'
charArray0[1] = 'k'
charArray0[2] = 'K'
charArray0[3] = ';'
int0 = 13
string0 = "ZFGQZeWKcq"
string1 = WordUtils.abbreviate("", 13, 13, "ZFGQZeWKcq")
int1 = (-1151)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1151
WordUtils.abbreviate(" is less than 0: ", (-1151), (-1151), "@yJ@qRkxH+,!")

# Test 568
# --- translated method: test568 ---
charArray0 = new char[7]
charArray0[0] = 't'
charArray0[1] = 'k'
charArray0[2] = 'K'
charArray0[3] = ';'
string0 = WordUtils.abbreviate("", 13, 13, "ZFGQZeWKcq")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1151
WordUtils.abbreviate(" is less than 0: ", (-1151), (-1151), "@yJ@qRkxH+,!")

# Test 24
# --- translated method: test24_dup4 ---
charArray0 = new char[5]
charArray0[0] = 'n'
charArray0[1] = 'a'
charArray0[2] = ']'
charArray0[3] = 'J'
charArray0[4] = '('
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate_orig("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1")

# Test 3
# --- translated method: test3_dup4 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = '+'
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")

# Test 23360
# --- translated method: test23360 ---
charArray0 = new char[4]
charArray0[1] = '\u0000'
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.capitalizeFully("")
string2 = WordUtils.capitalize("java.vendor")
string3 = WordUtils.abbreviate_orig("", (-351), (-5), "")
string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-5), 575, "")
string5 = WordUtils.abbreviate("", 2039, 2039, "")
string6 = WordUtils.abbreviate("", 2039, (-2343), "hmMaY=sc:iL!R")
string7 = WordUtils.initials("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("@mDc)", 575, 178, "org.apache.commons.lang.WordUtils")

# Test 20299
# --- translated method: test20299 ---
charArray0 = new char[4]
charArray0[1] = '\u0000'
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.capitalizeFully("")
string2 = WordUtils.capitalize("java.vendor")
string3 = WordUtils.abbreviate_orig("", (-351), (-1), "")
string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), (-1), "")
string5 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-783), 10, "")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("hmMaY=sc:iL!R", 22, '\u0000', "")

# Test 20115
# --- translated method: test20115 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = '+'
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.capitalizeFully("")
string2 = WordUtils.capitalize("java.vendor")
string3 = WordUtils.abbreviate_orig("", (-351), (-1), "")
string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "")
string5 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-783), 10, "")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("hmMaY=sc:iL!R", 22, 575, "")

# Test 6964
# --- translated method: test6964 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = '+'
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.capitalizeFully("")
string2 = WordUtils.capitalize("java.vendor")
string3 = WordUtils.abbreviate_orig("", (-351), (-1), "")
string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "")
string5 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), 2039, 2039, JObject(None, JClass("java.lang.String")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("Java.vendor", 2039, (-1), "|% tw<|&768))JFloat(5)\"")

# Test 6910
# --- translated method: test6910 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = '+'
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.capitalizeFully("")
string2 = WordUtils.abbreviate_orig("", (-351), (-1), "")
string3 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "")
string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-783), 10, "")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("hmMaY=sc:iL!R", 22, 575, "")

# Test 6730
# --- translated method: test6730 ---
charArray0 = new char[4]
charArray0[1] = '\u0000'
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.capitalizeFully("")
string2 = WordUtils.abbreviate_orig("", (-351), (-1), "")
string3 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "")
string4 = WordUtils.abbreviate("", 2039, 2039, "")
string5 = WordUtils.abbreviate("", 2039, (-2343), "hmMaY=sc:iL!R")
string6 = WordUtils.capitalizeFully("_-x")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate(" ", 575, 575, "&O")

# Test 6135
# --- translated method: test6135 ---
charArray0 = new char[4]
charArray0[1] = '\u0000'
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.capitalizeFully("")
string2 = WordUtils.capitalize("java.vendor")
string3 = WordUtils.abbreviate_orig("", (-351), (-1), "")
string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "")
string5 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), 2039, 2039, JObject(None, JClass("java.lang.String")))
string6 = WordUtils.abbreviate("", 2039, (-2343), "hmMaY=sc:iL!R")
string7 = WordUtils.capitalizeFully("_-x")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate(" ", 575, 575, "&O")

# Test 5869
# --- translated method: test5869 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = '+'
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.capitalizeFully("")
string2 = WordUtils.capitalize("java.vendor")
string3 = WordUtils.abbreviate_orig("", (-351), (-1), "")
string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "")
string5 = WordUtils.abbreviate("", 4, 575, "")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("_-x o>!sH/IJr)", 2039, 4, ") ^L~[>\u0007Qy>")

# Test 5220
# --- translated method: test5220 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = '+'
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.capitalizeFully("")
string2 = WordUtils.capitalize("java.vendor")
string3 = WordUtils.abbreviate_orig("", (-351), (-1), "")
string4 = WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), 575, "")
string5 = WordUtils.abbreviate(JObject(None, JClass("java.lang.String")), 2039, 2039, JObject(None, JClass("java.lang.String")))
string6 = WordUtils.abbreviate("", 2039, (-2343), "hmMaY=sc:iL!R")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("nvI(o%a?q)", 248, 17, "nvI(o%a?q)")

# Test 23511
# --- translated method: test23511 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 4230, (-468), "v/3j")

# Test 12740
# --- translated method: test12740 ---
charArray0 = new char[4]
charArray0[1] = '\u0000'
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.capitalizeFully("")
string2 = WordUtils.capitalize("java.vendor")
string3 = WordUtils.abbreviate_orig("", (-351), (-1), "")
int0 = 575
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
WordUtils.abbreviate("_-x o>!sH/IJr)", (-1), (-351), "")

# Test 11754
# --- translated method: test11754 ---
string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j")
string1 = WordUtils.abbreviate_orig(" ", 1, 743, "")
string2 = WordUtils.abbreviate("", 1765, 1765, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate(";_b", 30, 1, " ")

# Test 24
# --- translated method: test24_dup5 ---
charArray0 = new char[5]
charArray0[0] = 'n'
charArray0[1] = 'a'
charArray0[2] = ']'
charArray0[3] = 'J'
charArray0[4] = '('
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate_orig("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1")

# Test 3
# --- translated method: test3_dup5 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = '+'
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")

# Test 22128
# --- translated method: test22128 ---
string0 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 10, "r``")
string1 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C")
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate_orig("", (-1068), 10, "!3)iu$.5y_ybs;")
charArray0 = new char[2]
charArray0[1] = '\u0000'
string3 = WordUtils.uncapitalize("Z~,?K{>(NU %", charArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("Z~,?K{>(NU %", 13, 45, "Z~,?K{>(NU.yPM+!LHC}ai^S'<;C")

# Test 22086
# --- translated method: test22086 ---
string0 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 10, "r``")
string1 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C")
wordUtils0 = WordUtils()
string2 = WordUtils.uncapitalize(".yPM+!LHC}ai^S'<;C")
charArray0 = new char[2]
charArray0[0] = '\\'
charArray0[1] = ','
string3 = WordUtils.uncapitalize("", charArray0)
string4 = WordUtils.abbreviate("", 13, 45, "Z~,?K{>(NU.yPM+!LHC}ai^S'<;C")
string5 = WordUtils.wrap("r``", 45, "Z~,?K{>(NU %", False)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate(" ", 10, 1326, "")

# Test 20726
# --- translated method: test20726 ---
string0 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 10, "r``")
string1 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C")
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate_orig("", (-1068), 10, "!m3)iu$.5y_ybs;")
charArray0 = new char[2]
charArray0[1] = '\u0000'
string3 = WordUtils.uncapitalize("Z~,?K{>(NU %", charArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("Z~,?K{>(NU %", 13, 45, "Z~,?K{>(NU.yPM+!LHC}ai^S'<;C")

# Test 22170
# --- translated method: test22170 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")

# Test 21401
# --- translated method: test21401 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")

# Test 17522
# --- translated method: test17522 ---
string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 64, 64, "eptD4#0}1&7Dv/3j")

# Test 18561
# --- translated method: test18561 ---
string0 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 10, "r``")
string1 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C")
wordUtils0 = WordUtils()
string2 = WordUtils.capitalizeFully("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("HN", 32, 1326, "&")

# Test 1616
# --- translated method: test1616 ---
charArray0 = new char[4]
charArray0[0] = '+'
string0 = " +UK"
string1 = WordUtils.initials(" +UK", charArray0)
string2 = WordUtils.swapCase("PZ0")
int0 = (-372)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -372
WordUtils.abbreviate_orig(" U", (-372), (-372), "PZ0")
} catch(Throwable t) {
verifyOracleException(t)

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
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 98
WordUtils.abbreviate_orig(" ", 'b', 'L', " <")
} catch(Throwable t) {
verifyOracleException(t)

# Test 36
# --- translated method: test36 ---
string0 = WordUtils.swapCase("file.separator")
int0 = 794
string1 = WordUtils.wrap("", 794)
string2 = ""
string3 = WordUtils.swapCase("")
string4 = WordUtils.capitalizeFully("")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 144
WordUtils.abbreviate_orig("OcqgeoK6Z6(\f", 144, (-1), "")
} catch(Throwable t) {
verifyOracleException(t)

# Test 24
# --- translated method: test24 ---
charArray0 = new char[5]
charArray0[0] = 'n'
charArray0[1] = 'a'
charArray0[2] = ']'
charArray0[3] = 'J'
charArray0[4] = '('
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate_orig("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1")

# Test 18
# --- translated method: test18 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = ''
string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j")
wordUtils0 = WordUtils()
string1 = WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 4, 1453, "org.apache.commons.lang.WordUtils")
string2 = WordUtils.initials("eptD4#0}1&7Dv/3j", charArray0)
string3 = WordUtils.swapCase(JObject(None, JClass("java.lang.String")))
string4 = WordUtils.abbreviate_orig("java.endorsed.dirs", 4, 4, "java.endorsed.dirs")
string5 = WordUtils.capitalize("eptD4#0}1&7Dv/3j", charArray0)
string6 = WordUtils.initials("EptD4#0}1&7Dv/3j")
string7 = WordUtils.abbreviate_orig("javajava.endorsed.dirs", (-967), 4, "java.endorsed.dirs")
string8 = WordUtils.capitalize(" ", charArray0)
string9 = WordUtils.capitalize("javajava.endorsed.dirs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate(" ", 64, (-2943), "javajava.endorsed.dirs")

# Test 3
# --- translated method: test3 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = '+'
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")

# Test 304
# --- translated method: test304 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")

# Test 22086
# --- translated method: test22086 ---
string0 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 10, "r``")
string1 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C")
wordUtils0 = WordUtils()
string2 = WordUtils.uncapitalize(".yPM+!LHC}ai^S'<;C")
charArray0 = new char[2]
charArray0[0] = '\\'
charArray0[1] = ','
string3 = WordUtils.uncapitalize("", charArray0)
string4 = WordUtils.abbreviate("", 13, 45, "Z~,?K{>(NU.yPM+!LHC}ai^S'<;C")
string5 = WordUtils.wrap("r``", 45, "Z~,?K{>(NU %", False)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate(" ", 10, 1326, "")

# Test 20726
# --- translated method: test20726 ---
string0 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 10, "r``")
string1 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C")
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate_orig("", (-1068), 10, "!m3)iu$.5y_ybs;")
charArray0 = new char[2]
charArray0[1] = '\u0000'
string3 = WordUtils.uncapitalize("Z~,?K{>(NU %", charArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("Z~,?K{>(NU %", 13, 45, "Z~,?K{>(NU.yPM+!LHC}ai^S'<;C")

# Test 22170
# --- translated method: test22170 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")

# Test 21401
# --- translated method: test21401 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")

# Test 17522
# --- translated method: test17522 ---
string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 64, 64, "eptD4#0}1&7Dv/3j")

# Test 18561
# --- translated method: test18561 ---
string0 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 10, "r``")
string1 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C")
wordUtils0 = WordUtils()
string2 = WordUtils.capitalizeFully("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("HN", 32, 1326, "&")

# Test 1616
# --- translated method: test1616 ---
charArray0 = new char[4]
charArray0[0] = '+'
string0 = " +UK"
string1 = WordUtils.initials(" +UK", charArray0)
string2 = WordUtils.swapCase("PZ0")
int0 = (-372)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -372
WordUtils.abbreviate_orig(" U", (-372), (-372), "PZ0")
} catch(Throwable t) {
verifyOracleException(t)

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
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 98
WordUtils.abbreviate_orig(" ", 'b', 'L', " <")
} catch(Throwable t) {
verifyOracleException(t)

# Test 36
# --- translated method: test36 ---
string0 = WordUtils.swapCase("file.separator")
int0 = 794
string1 = WordUtils.wrap("", 794)
string2 = ""
string3 = WordUtils.swapCase("")
string4 = WordUtils.capitalizeFully("")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 144
WordUtils.abbreviate_orig("OcqgeoK6Z6(\f", 144, (-1), "")
} catch(Throwable t) {
verifyOracleException(t)

# Test 24
# --- translated method: test24 ---
charArray0 = new char[5]
charArray0[0] = 'n'
charArray0[1] = 'a'
charArray0[2] = ']'
charArray0[3] = 'J'
charArray0[4] = '('
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate_orig("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1")

# Test 20726
# --- translated method: test20726 ---
string0 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 10, "r``")
string1 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C")
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate_orig("", (-1068), 10, "!m3)iu$.5y_ybs;")
charArray0 = new char[2]
charArray0[1] = '\u0000'
string3 = WordUtils.uncapitalize("Z~,?K{>(NU %", charArray0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("Z~,?K{>(NU %", 13, 45, "Z~,?K{>(NU.yPM+!LHC}ai^S'<;C")

# Test 22170
# --- translated method: test22170 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")

# Test 21401
# --- translated method: test21401 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")

# Test 17522
# --- translated method: test17522 ---
string0 = WordUtils.abbreviate_orig("eptD4#0}1&7D cEPd", 4, '+', "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("eptD4#0}1&7Dv/3j", 64, 64, "eptD4#0}1&7Dv/3j")

# Test 22170
# --- translated method: test22170 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")

# Test 21401
# --- translated method: test21401 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?sFn)\"G/40 \u0000T")

# Test 18561
# --- translated method: test18561 ---
string0 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 10, "r``")
string1 = WordUtils.abbreviate_orig("Z~,?K{>(NU %", 10, 1326, ".yPM+!LHC}ai^S'<;C")
wordUtils0 = WordUtils()
string2 = WordUtils.capitalizeFully("")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("HN", 32, 1326, "&")

# Test 1616
# --- translated method: test1616 ---
charArray0 = new char[4]
charArray0[0] = '+'
string0 = " +UK"
string1 = WordUtils.initials(" +UK", charArray0)
string2 = WordUtils.swapCase("PZ0")
int0 = (-372)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -372
WordUtils.abbreviate_orig(" U", (-372), (-372), "PZ0")
} catch(Throwable t) {
verifyOracleException(t)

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
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 98
WordUtils.abbreviate_orig(" ", 'b', 'L', " <")
} catch(Throwable t) {
verifyOracleException(t)

# Test 36
# --- translated method: test36 ---
string0 = WordUtils.swapCase("file.separator")
int0 = 794
string1 = WordUtils.wrap("", 794)
string2 = ""
string3 = WordUtils.swapCase("")
string4 = WordUtils.capitalizeFully("")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 144
WordUtils.abbreviate_orig("OcqgeoK6Z6(\f", 144, (-1), "")
} catch(Throwable t) {
verifyOracleException(t)

# Test 24
# --- translated method: test24 ---
charArray0 = new char[5]
charArray0[0] = 'n'
charArray0[1] = 'a'
charArray0[2] = ']'
charArray0[3] = 'J'
charArray0[4] = '('
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate_orig("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1")

# Test 24
# --- translated method: test24_dup6 ---
charArray0 = new char[5]
charArray0[0] = 'n'
charArray0[1] = 'a'
charArray0[2] = ']'
charArray0[3] = 'J'
charArray0[4] = '('
string0 = WordUtils.initials("", charArray0)
string1 = WordUtils.initials("4.1", charArray0)
wordUtils0 = WordUtils()
string2 = WordUtils.abbreviate_orig("", 1, 16, " ")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("'Mh{Dq.=6:", 697, 0, "4.1")

# Test 3
# --- translated method: test3_dup6 ---
charArray0 = new char[4]
charArray0[0] = '+'
charArray0[1] = '+'
string0 = WordUtils.abbreviate("l30?<Fn;\"G/40 \u0000T", (-3949), 13, "v/3j")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")

# Test 304
# --- translated method: test304 ---
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("v/3j", 948, (-3949), "l30?<Fn;\"G/40 \u0000T")

# Test 23548
# --- translated method: test23548 ---
string0 = WordUtils.abbreviate("l30?sFn)\"G/40 \u0000T", (-3949), 13, "v/3j")
string1 = WordUtils.initials("")
string2 = WordUtils.abbreviate("", 52, 52, "")
string3 = WordUtils.initials("")
string4 = WordUtils.abbreviate_orig("PX7lIG C25a\"", (-3834), 32, "")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
WordUtils.abbreviate("d$z^]Oa:i>&Z]-aO", 2221, 32, JObject(None, JClass("java.lang.String")))
