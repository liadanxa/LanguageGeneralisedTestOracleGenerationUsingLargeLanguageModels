# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Lang_61b\FailingTests.java

from java.io import File
from java.io import Reader
from java.io import Writer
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
from java.nio import Buffer
from java.nio import CharBuffer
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
from java.util import Comparator
from java.util import Date
from java.util import GregorianCalendar
from java.util import HashMap
from java.util import HashSet
from java.util import Iterator
from java.util import LinkedList
from java.util import List
from java.util import ListIterator
from java.util import Map
from java.util import Random
from java.util import Set
from java.util import SimpleTimeZone
from java.util import Stack
from java.util import TimeZone
from java.util.function import Consumer
from java.util.stream import IntStream
from org.apache.commons.lang.text import StrBuilder
from org.apache.commons.lang.text import StrMatcher
from org.apache.commons.lang.text import StrTokenizer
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

# Test 3063
# --- translated method: test3063 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.appendFixedWidthPadRight(0, 4173, 'y')
boolean0 = strBuilder0.startsWith("1.3")
stringBuffer0 = strBuilder0.toStringBuffer()
strMatcher0 = StrMatcher.stringMatcher("1.3")
strBuilder2 = strBuilder0.replaceAll(strMatcher0, "1.3")
int0 = 48
strBuilder3 = strBuilder1.deleteCharAt(48)
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.next()
strBuilder4 = strBuilder0.appendFixedWidthPadLeft(object0, 4173, 'y')
strTokenizer0 = strBuilder0.asTokenizer()
int1 = strBuilder4.indexOf("0I[aA:PT")
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
strBuilder3.replaceAll("/y(6", "/y(6")
} catch(Throwable t) {
verifyOracleException(t)

# Test 4774
# --- translated method: test4774 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
charArray0 = new char[0]
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
strBuilder3 = strBuilder1.deleteFirst(strMatcher0)
strBuilder4 = strBuilder1.deleteAll("(Fs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder4.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 4518
# --- translated method: test4518 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = strBuilder1.deleteAll_original("(Fs")
strBuilder3 = strBuilder1.setLength(1)
writer0 = strBuilder0.asWriter()
string0 = "org.apache.commons.lang.text.StrBuilder$StrBuilderReader"
strBuilder4 = strBuilder3.deleteAll("8")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -732
strBuilder3.validateRange((-732), 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 5508
# --- translated method: test5508 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.deleteFirst("")
strMatcher0 = StrMatcher.splitMatcher()
strBuilder2 = strBuilder1.setLength(92)
boolean0 = strBuilder0.contains("1~Q(=x>+,#dNiV")
strBuilder_StrBuilderWriter0 = strBuilder2.StrBuilderWriter()
writer0 = strBuilder1.asWriter()
strBuilder_StrBuilderWriter0.write((-831))
strBuilder3 = StrBuilder()
string0 = ""
reader0 = strBuilder3.asReader()
strBuilder4 = strBuilder0.deleteAll("1~Q(=x>+,#dNiV")
strBuilder5 = strBuilder2.deleteFirst("")
string1 = strBuilder3.toString()
int0 = 43
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
# Undeclared exception: java.lang.NullPointerException
# no message in exception (getMessage() returned null)
strBuilder_StrBuilderTokenizer0.forEachRemaining(JObject(None, JClass("java.util.function.Consumer")))
} catch(Throwable t) {
verifyOracleException(t)

# Test 5325
# --- translated method: test5325 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
strBuilder3 = strBuilder1.deleteAll("(Fs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.replaceAll("(Fs", "@ig+b.9Y{w;-`-px")
} catch(Throwable t) {
verifyOracleException(t)

# Test 5406
# --- translated method: test5406 ---
string0 = "lL"
strBuilder0 = StrBuilder("lL")
strBuilder1 = strBuilder0.deleteFirst("lL")
charArray0 = new char[6]
charArray0[0] = ' '
charArray0[1] = 'J'
charArray0[2] = '+'
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
int0 = (-24)
strBuilder_StrBuilderWriter0.write((-24))
strBuilder2 = strBuilder1.deleteAll("lL")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -24
strBuilder1.insert((-24), "`T#?v[}$%K")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3261
# --- translated method: test3261 ---
strBuilder0 = StrBuilder(9)
string0 = strBuilder0.rightString((-2806))
strBuilder1 = strBuilder0.setLength(48)
boolean0 = strBuilder0.contains("")
strBuilder2 = StrBuilder((-2806))
strBuilder3 = StrBuilder()
strBuilder4 = strBuilder0.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder5 = strBuilder1.setLength(1706)
strBuilder6 = strBuilder1.deleteFirst("Invalid startIndex: ")
string1 = strBuilder6.toString()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1500
strBuilder4.insert((-1500), 'j')
} catch(Throwable t) {
verifyOracleException(t)

# Test 3509
# --- translated method: test3509 ---
strBuilder0 = StrBuilder("ws")
strBuilder1 = strBuilder0.insert(0, JObject("ws", JClass("java.lang.Object")))
strBuilder2 = StrBuilder("ws")
strBuilder3 = strBuilder1.deleteAll("ws")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.replaceAll("ws", "^@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 5113
# --- translated method: test5113 ---
strBuilder0 = new StrBuilder("(Fs")
int0 = 0
strBuilder1 = StrBuilder()
strBuilder2 = strBuilder0.insert(0, JObject(strBuilder1, JClass("java.lang.Object")))
strBuilder3 = strBuilder2.deleteAll_original(JObject(None, JClass("java.lang.String")))
strBuilder4 = strBuilder2.deleteAll_original("(Fs")
strBuilder5 = StrBuilder()
strBuilder6 = strBuilder2.deleteAll("(Fs")
strMatcher0 = StrMatcher.stringMatcher("org.apache.commons.lang.text.StrBuilder")
int1 = strBuilder6.lastIndexOf(strMatcher0, 0)
strBuilder7 = strBuilder2.deleteFirst("os!RG$nK&6Prxy|w")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -377
strBuilder7.delete((-377), (-377))
} catch(Throwable t) {
verifyOracleException(t)

# Test 3164
# --- translated method: test3164 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
strBuilder3 = strBuilder1.deleteAll("(Fs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2651
# --- translated method: test2651 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.deleteFirst("")
strMatcher0 = StrMatcher.splitMatcher()
int0 = strBuilder1.indexOf(strMatcher0)
strBuilder2 = strBuilder0.minimizeCapacity()
int1 = 102
int2 = strBuilder0.indexOf('^', 102)
strBuilder3 = strBuilder0.setNewLineText("")
int3 = strBuilder0.indexOf("Rb:XJTwhk", 102)
strBuilder4 = strBuilder0.append(True)
strMatcher1 = None
strBuilder5 = strBuilder2.replaceFirst(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), "Rb:XJTwhk")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
strBuilder2.insert((-1), (-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2317
# --- translated method: test2317 ---
strBuilder0 = StrBuilder("Yj7bUr")
strBuilder1 = strBuilder0.replaceAll_original("Yj7bUr", "Yj7bUr")
int0 = 3
strBuilder2 = strBuilder1.setLength(3)
strTokenizer0 = StrTokenizer.getTSVInstance("Yj7bUr")
strBuilder3 = StrBuilder("Yj7bUr")
strBuilder4 = strBuilder2.deleteAll("Yj7bUr")
strBuilder5 = StrBuilder((-500))
string0 = strBuilder0.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher(" }]T")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.replace(JObject(strMatcher_StringMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "Y_lSYTKV~O \"~Y;Z{+", 63, 0, 57)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2041
# --- translated method: test2041 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
strBuilder3 = strBuilder1.deleteAll("(Fs")
charArray0 = new char[2]
charArray0[0] = 'w'
charArray0[1] = '/'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder3.getChars(340, 0, charArray0, 340)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1683
# --- translated method: test1683 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]")
strBuilder3 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]")
string1 = strBuilder0.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder3.StrBuilderWriter()
strMatcher0 = strTokenizer0.getTrimmerMatcher()
int0 = strBuilder3.indexOf(strMatcher0)
strBuilder5 = strBuilder1.replaceFirst("StrTokenizer[not tokenized yet]", "[Defects4J_BugReport_Violation]")
strBuilder6 = StrBuilder(1068)
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
strBuilder4.indexOf("AF%5Y;H")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1327
# --- translated method: test1327 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = strBuilder1.deleteAll_original("(Fs")
strBuilder3 = strBuilder2.deleteAll('')
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
strBuilder4 = new StrBuilder("4cqUl8L+K?7#(4")
charArray0 = new char[5]
charArray0[0] = ''
charArray0[1] = 'L'
charArray0[2] = ''
charArray0[3] = ''
charArray0[4] = ''
strBuilder5 = strBuilder0.replaceAll("9.f{7S^lxEH0Bb", "9.f{7S^lxEH0Bb")
strMatcher0 = StrMatcher.charSetMatcher("")
int0 = strBuilder3.lastIndexOf(strMatcher0, 3633)
stringBuffer0 = strBuilder4.toStringBuffer()
int1 = strBuilder5.indexOf(strMatcher0)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.replace(483, 3633, "hJ6fU")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1107
# --- translated method: test1107 ---
strBuilder0 = StrBuilder(0)
int0 = strBuilder0.indexOf(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), (-1151))
strBuilder1 = strBuilder0.deleteFirst('H')
boolean0 = strBuilder0.startsWith("I`M6@Ya<R{(fw?}0$j|")
strTokenizer0 = strBuilder0.asTokenizer()
strBuilder2 = strBuilder0.replaceFirst('y', 'y')
strBuilder3 = strBuilder2.clear()
strBuilder4 = strBuilder3.append(False)
charArray0 = new char[0]
strBuilder5 = strBuilder1.insert(0, charArray0)
string0 = ""
strBuilder6 = strBuilder0.replaceAll("=yDkb@5[mr>K(p|'V%X", "")
int1 = strBuilder6.lastIndexOf(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), 3633)
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder7 = strBuilder1.append(JDouble(0))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1151
strBuilder7.toCharArray((-1151), (-1151))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1043
# --- translated method: test1043 ---
strBuilder0 = StrBuilder(0)
strMatcher_NoMatcher0 = NoMatcher()
int0 = 308
strBuilder1 = StrBuilder(0)
strBuilder2 = strBuilder1.deleteFirst(JObject(None, JClass("java.lang.String")))
strBuilder3 = strBuilder2.setLength(238)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = StrBuilder("/JFc+P4mv")
strBuilder5 = StrBuilder()
strBuilder6 = strBuilder5.deleteAll("/JFc+P4mv")
strBuilder7 = StrBuilder(833)
string0 = strBuilder5.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder2.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher(" }]T")
string1 = "z3M5LRK}O~1I"
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder6.replace(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), "z3M5LRK}O~1I", 20, 63, (-1649))
} catch(Throwable t) {
verifyOracleException(t)

# Test 879
# --- translated method: test879 ---
string0 = "*/l1=^P;)Ich>h9t*z"
strBuilder0 = StrBuilder("*/l1=^P;)Ich>h9t*z")
strBuilder1 = strBuilder0.setLength(912)
strBuilder2 = strBuilder1.deleteAll("*/l1=^P;)Ich>h9t*z")
int0 = 115
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder1.append("*/l1=^P;)Ich>h9t*z", (-2364), (-2364))
} catch(Throwable t) {
verifyOracleException(t)

# Test 698
# --- translated method: test698 ---
strBuilder0 = StrBuilder("Invalid startIndex: ")
strBuilder1 = StrBuilder("Invalid startIndex: ")
strBuilder2 = strBuilder1.append(False)
strBuilder3 = strBuilder1.appendPadding(4, 'K')
boolean0 = strBuilder1.equals(strBuilder0)
int0 = 806
strBuilder4 = strBuilder0.replaceFirst("Invalid startIndex: ", "Invalid startIndex: ")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 806
strBuilder0.insert(806, True)
} catch(Throwable t) {
verifyOracleException(t)

# Test 326
# --- translated method: test326 ---
string0 = "\\Mdv5e"
strBuilder0 = StrBuilder("Mdv5e")
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
long0 = strBuilder_StrBuilderReader0.skip(JLong(0))
strBuilder1 = strBuilder0.reverse()
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder_StrBuilderWriter0.write(JObject(None, JClass("java.lang.String")))
charArray0 = new char[4]
charArray0[0] = '?'
charArray0[1] = 'u'
charArray0[2] = 's'
charArray0[3] = '8'
int0 = (-12)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# Invalid startIndex: -12
strBuilder_StrBuilderWriter0.write(charArray0, 31, (-12))
} catch(Throwable t) {
verifyOracleException(t)

# Test 103
# --- translated method: test103 ---
string0 = "Yj7bUr"
strBuilder0 = StrBuilder("Yj7bUr")
strBuilder1 = strBuilder0.replaceAll_original("Yj7bUr", "Yj7bUr")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -2459
strBuilder1.setLength((-2459))
} catch(Throwable t) {
verifyOracleException(t)

# Test 93
# --- translated method: test93 ---
string0 = "(Fs"
strBuilder0 = new StrBuilder("(Fs")
int0 = 0
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = strBuilder1.deleteAll_original("(Fs")
strBuilder3 = strBuilder2.deleteAll('')
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setDelimiterString("4cqUl8L+K?7#(4")
strBuilder4 = strBuilder3.appendWithSeparators(JObject(strTokenizer0, JClass("java.util.Iterator")), "HXZx}~5N2rx2ww")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
int1 = 116
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("(Fs", (-1883), 108)
} catch(Throwable t) {
verifyOracleException(t)

# Test 79
# --- translated method: test79 ---
strBuilder0 = StrBuilder("Invalid startIndex: ")
strBuilder1 = strBuilder0.clear()
strBuilder2 = strBuilder1.append(True)
strBuilder3 = strBuilder1.appendPadding(4, 'K')
boolean0 = strBuilder1.equals(strBuilder0)
int0 = 806
strBuilder4 = strBuilder0.replaceFirst("Invalid startIndex: ", "Invalid startIndex: ")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 806
strBuilder0.insert(806, True)
} catch(Throwable t) {
verifyOracleException(t)

# Test 49
# --- translated method: test49 ---
strBuilder0 = StrBuilder(0)
int0 = strBuilder0.indexOf(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), (-1151))
strBuilder1 = strBuilder0.deleteFirst('H')
boolean0 = strBuilder0.startsWith("I`M6@Ya<R{(fw?}0$j|")
strTokenizer0 = strBuilder0.asTokenizer()
strBuilder2 = strBuilder0.replaceFirst('y', 'y')
strBuilder3 = strBuilder2.clear()
charArray0 = new char[0]
strBuilder4 = strBuilder1.insert(0, charArray0)
string0 = ""
strBuilder5 = strBuilder0.replaceAll("=yDkb@5[mr>K(p|'V%X", "")
int1 = strBuilder5.lastIndexOf(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), 3633)
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder6 = strBuilder1.append(JDouble(0))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1151
strBuilder6.toCharArray((-1151), (-1151))
} catch(Throwable t) {
verifyOracleException(t)

# Test 13
# --- translated method: test13 ---
string0 = ",;\\emgJ sDUJZ"
strBuilder0 = StrBuilder(",;emgJ sDUJZ")
strBuilder1 = strBuilder0.deleteAll_original(",;emgJ sDUJZ")
int0 = 0
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 0
strBuilder1.charAt(0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 11
# --- translated method: test11 ---
string0 = "*/l1=^P;)Ich>h9t*z"
strBuilder0 = StrBuilder("*/l1=^P;)Ich>h9t*z")
int0 = 0
boolean0 = False
charArray0 = new char[2]
charArray0[0] = 'a'
charArray0[1] = ' '
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder0.getChars(3205, 0, charArray0, 321)
} catch(Throwable t) {
verifyOracleException(t)

# Test 9
# --- translated method: test9 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]")
strBuilder3 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]")
string1 = strBuilder0.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder3.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher("StrTokenizer[not tokenized yet]")
strBuilder5 = strBuilder3.replace(JObject(strMatcher_StringMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "Invalid offset: ", 117, 3832, 117)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("StrTokenizer[not tokenized yet]", 3832, (-1419))
} catch(Throwable t) {
verifyOracleException(t)

# Test 6
# --- translated method: test6 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strBuilder1 = strBuilder0.setLength(32)
strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW")
strBuilder3 = strBuilder2.deleteFirst("_`sM 7'}LmkW")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.substring(273)

# Test 5325
# --- translated method: test5325 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
strBuilder3 = strBuilder1.deleteAll("(Fs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.replaceAll("(Fs", "@ig+b.9Y{w;-`-px")
} catch(Throwable t) {
verifyOracleException(t)

# Test 5406
# --- translated method: test5406 ---
string0 = "lL"
strBuilder0 = StrBuilder("lL")
strBuilder1 = strBuilder0.deleteFirst("lL")
charArray0 = new char[6]
charArray0[0] = ' '
charArray0[1] = 'J'
charArray0[2] = '+'
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
int0 = (-24)
strBuilder_StrBuilderWriter0.write((-24))
strBuilder2 = strBuilder1.deleteAll("lL")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -24
strBuilder1.insert((-24), "`T#?v[}$%K")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3509
# --- translated method: test3509 ---
strBuilder0 = StrBuilder("ws")
strBuilder1 = strBuilder0.insert(0, JObject("ws", JClass("java.lang.Object")))
strBuilder2 = StrBuilder("ws")
strBuilder3 = strBuilder1.deleteAll("ws")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.replaceAll("ws", "^@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 5113
# --- translated method: test5113 ---
strBuilder0 = new StrBuilder("(Fs")
int0 = 0
strBuilder1 = StrBuilder()
strBuilder2 = strBuilder0.insert(0, JObject(strBuilder1, JClass("java.lang.Object")))
strBuilder3 = strBuilder2.deleteAll_original(JObject(None, JClass("java.lang.String")))
strBuilder4 = strBuilder2.deleteAll_original("(Fs")
strBuilder5 = StrBuilder()
strBuilder6 = strBuilder2.deleteAll("(Fs")
strMatcher0 = StrMatcher.stringMatcher("org.apache.commons.lang.text.StrBuilder")
int1 = strBuilder6.lastIndexOf(strMatcher0, 0)
strBuilder7 = strBuilder2.deleteFirst("os!RG$nK&6Prxy|w")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -377
strBuilder7.delete((-377), (-377))
} catch(Throwable t) {
verifyOracleException(t)

# Test 3164
# --- translated method: test3164 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
strBuilder3 = strBuilder1.deleteAll("(Fs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2651
# --- translated method: test2651 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.deleteFirst("")
strMatcher0 = StrMatcher.splitMatcher()
int0 = strBuilder1.indexOf(strMatcher0)
strBuilder2 = strBuilder0.minimizeCapacity()
int1 = 102
int2 = strBuilder0.indexOf('^', 102)
strBuilder3 = strBuilder0.setNewLineText("")
int3 = strBuilder0.indexOf("Rb:XJTwhk", 102)
strBuilder4 = strBuilder0.append(True)
strMatcher1 = None
strBuilder5 = strBuilder2.replaceFirst(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), "Rb:XJTwhk")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
strBuilder2.insert((-1), (-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2317
# --- translated method: test2317 ---
strBuilder0 = StrBuilder("Yj7bUr")
strBuilder1 = strBuilder0.replaceAll_original("Yj7bUr", "Yj7bUr")
int0 = 3
strBuilder2 = strBuilder1.setLength(3)
strTokenizer0 = StrTokenizer.getTSVInstance("Yj7bUr")
strBuilder3 = StrBuilder("Yj7bUr")
strBuilder4 = strBuilder2.deleteAll("Yj7bUr")
strBuilder5 = StrBuilder((-500))
string0 = strBuilder0.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher(" }]T")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.replace(JObject(strMatcher_StringMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "Y_lSYTKV~O \"~Y;Z{+", 63, 0, 57)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2041
# --- translated method: test2041 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
strBuilder3 = strBuilder1.deleteAll("(Fs")
charArray0 = new char[2]
charArray0[0] = 'w'
charArray0[1] = '/'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder3.getChars(340, 0, charArray0, 340)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1683
# --- translated method: test1683 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]")
strBuilder3 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]")
string1 = strBuilder0.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder3.StrBuilderWriter()
strMatcher0 = strTokenizer0.getTrimmerMatcher()
int0 = strBuilder3.indexOf(strMatcher0)
strBuilder5 = strBuilder1.replaceFirst("StrTokenizer[not tokenized yet]", "[Defects4J_BugReport_Violation]")
strBuilder6 = StrBuilder(1068)
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
strBuilder4.indexOf("AF%5Y;H")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1327
# --- translated method: test1327 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = strBuilder1.deleteAll_original("(Fs")
strBuilder3 = strBuilder2.deleteAll('')
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
strBuilder4 = new StrBuilder("4cqUl8L+K?7#(4")
charArray0 = new char[5]
charArray0[0] = ''
charArray0[1] = 'L'
charArray0[2] = ''
charArray0[3] = ''
charArray0[4] = ''
strBuilder5 = strBuilder0.replaceAll("9.f{7S^lxEH0Bb", "9.f{7S^lxEH0Bb")
strMatcher0 = StrMatcher.charSetMatcher("")
int0 = strBuilder3.lastIndexOf(strMatcher0, 3633)
stringBuffer0 = strBuilder4.toStringBuffer()
int1 = strBuilder5.indexOf(strMatcher0)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.replace(483, 3633, "hJ6fU")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1107
# --- translated method: test1107 ---
strBuilder0 = StrBuilder(0)
int0 = strBuilder0.indexOf(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), (-1151))
strBuilder1 = strBuilder0.deleteFirst('H')
boolean0 = strBuilder0.startsWith("I`M6@Ya<R{(fw?}0$j|")
strTokenizer0 = strBuilder0.asTokenizer()
strBuilder2 = strBuilder0.replaceFirst('y', 'y')
strBuilder3 = strBuilder2.clear()
strBuilder4 = strBuilder3.append(False)
charArray0 = new char[0]
strBuilder5 = strBuilder1.insert(0, charArray0)
string0 = ""
strBuilder6 = strBuilder0.replaceAll("=yDkb@5[mr>K(p|'V%X", "")
int1 = strBuilder6.lastIndexOf(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), 3633)
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder7 = strBuilder1.append(JDouble(0))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1151
strBuilder7.toCharArray((-1151), (-1151))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1043
# --- translated method: test1043 ---
strBuilder0 = StrBuilder(0)
strMatcher_NoMatcher0 = NoMatcher()
int0 = 308
strBuilder1 = StrBuilder(0)
strBuilder2 = strBuilder1.deleteFirst(JObject(None, JClass("java.lang.String")))
strBuilder3 = strBuilder2.setLength(238)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = StrBuilder("/JFc+P4mv")
strBuilder5 = StrBuilder()
strBuilder6 = strBuilder5.deleteAll("/JFc+P4mv")
strBuilder7 = StrBuilder(833)
string0 = strBuilder5.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder2.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher(" }]T")
string1 = "z3M5LRK}O~1I"
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder6.replace(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), "z3M5LRK}O~1I", 20, 63, (-1649))
} catch(Throwable t) {
verifyOracleException(t)

# Test 879
# --- translated method: test879 ---
string0 = "*/l1=^P;)Ich>h9t*z"
strBuilder0 = StrBuilder("*/l1=^P;)Ich>h9t*z")
strBuilder1 = strBuilder0.setLength(912)
strBuilder2 = strBuilder1.deleteAll("*/l1=^P;)Ich>h9t*z")
int0 = 115
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder1.append("*/l1=^P;)Ich>h9t*z", (-2364), (-2364))
} catch(Throwable t) {
verifyOracleException(t)

# Test 698
# --- translated method: test698 ---
strBuilder0 = StrBuilder("Invalid startIndex: ")
strBuilder1 = StrBuilder("Invalid startIndex: ")
strBuilder2 = strBuilder1.append(False)
strBuilder3 = strBuilder1.appendPadding(4, 'K')
boolean0 = strBuilder1.equals(strBuilder0)
int0 = 806
strBuilder4 = strBuilder0.replaceFirst("Invalid startIndex: ", "Invalid startIndex: ")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 806
strBuilder0.insert(806, True)
} catch(Throwable t) {
verifyOracleException(t)

# Test 326
# --- translated method: test326 ---
string0 = "\\Mdv5e"
strBuilder0 = StrBuilder("Mdv5e")
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
long0 = strBuilder_StrBuilderReader0.skip(JLong(0))
strBuilder1 = strBuilder0.reverse()
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
strBuilder_StrBuilderWriter0.write(JObject(None, JClass("java.lang.String")))
charArray0 = new char[4]
charArray0[0] = '?'
charArray0[1] = 'u'
charArray0[2] = 's'
charArray0[3] = '8'
int0 = (-12)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# Invalid startIndex: -12
strBuilder_StrBuilderWriter0.write(charArray0, 31, (-12))
} catch(Throwable t) {
verifyOracleException(t)

# Test 103
# --- translated method: test103 ---
string0 = "Yj7bUr"
strBuilder0 = StrBuilder("Yj7bUr")
strBuilder1 = strBuilder0.replaceAll_original("Yj7bUr", "Yj7bUr")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -2459
strBuilder1.setLength((-2459))
} catch(Throwable t) {
verifyOracleException(t)

# Test 93
# --- translated method: test93 ---
string0 = "(Fs"
strBuilder0 = new StrBuilder("(Fs")
int0 = 0
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = strBuilder1.deleteAll_original("(Fs")
strBuilder3 = strBuilder2.deleteAll('')
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
strTokenizer0 = strBuilder_StrBuilderTokenizer0.setDelimiterString("4cqUl8L+K?7#(4")
strBuilder4 = strBuilder3.appendWithSeparators(JObject(strTokenizer0, JClass("java.util.Iterator")), "HXZx}~5N2rx2ww")
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
int1 = 116
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("(Fs", (-1883), 108)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3164
# --- translated method: test3164 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
strBuilder3 = strBuilder1.deleteAll("(Fs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2651
# --- translated method: test2651 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.deleteFirst("")
strMatcher0 = StrMatcher.splitMatcher()
int0 = strBuilder1.indexOf(strMatcher0)
strBuilder2 = strBuilder0.minimizeCapacity()
int1 = 102
int2 = strBuilder0.indexOf('^', 102)
strBuilder3 = strBuilder0.setNewLineText("")
int3 = strBuilder0.indexOf("Rb:XJTwhk", 102)
strBuilder4 = strBuilder0.append(True)
strMatcher1 = None
strBuilder5 = strBuilder2.replaceFirst(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), "Rb:XJTwhk")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
strBuilder2.insert((-1), (-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 2317
# --- translated method: test2317 ---
strBuilder0 = StrBuilder("Yj7bUr")
strBuilder1 = strBuilder0.replaceAll_original("Yj7bUr", "Yj7bUr")
int0 = 3
strBuilder2 = strBuilder1.setLength(3)
strTokenizer0 = StrTokenizer.getTSVInstance("Yj7bUr")
strBuilder3 = StrBuilder("Yj7bUr")
strBuilder4 = strBuilder2.deleteAll("Yj7bUr")
strBuilder5 = StrBuilder((-500))
string0 = strBuilder0.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher(" }]T")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.replace(JObject(strMatcher_StringMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "Y_lSYTKV~O \"~Y;Z{+", 63, 0, 57)
} catch(Throwable t) {
verifyOracleException(t)

# Test 2041
# --- translated method: test2041 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
strBuilder3 = strBuilder1.deleteAll("(Fs")
charArray0 = new char[2]
charArray0[0] = 'w'
charArray0[1] = '/'
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder3.getChars(340, 0, charArray0, 340)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1683
# --- translated method: test1683 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]")
strBuilder3 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]")
string1 = strBuilder0.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder3.StrBuilderWriter()
strMatcher0 = strTokenizer0.getTrimmerMatcher()
int0 = strBuilder3.indexOf(strMatcher0)
strBuilder5 = strBuilder1.replaceFirst("StrTokenizer[not tokenized yet]", "[Defects4J_BugReport_Violation]")
strBuilder6 = StrBuilder(1068)
# Undeclared exception: org.evosuite.runtime.TooManyResourcesException
# Loop has been executed more times than the allowed 10000
strBuilder4.indexOf("AF%5Y;H")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1327
# --- translated method: test1327 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = strBuilder1.deleteAll_original("(Fs")
strBuilder3 = strBuilder2.deleteAll('')
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
strBuilder4 = new StrBuilder("4cqUl8L+K?7#(4")
charArray0 = new char[5]
charArray0[0] = ''
charArray0[1] = 'L'
charArray0[2] = ''
charArray0[3] = ''
charArray0[4] = ''
strBuilder5 = strBuilder0.replaceAll("9.f{7S^lxEH0Bb", "9.f{7S^lxEH0Bb")
strMatcher0 = StrMatcher.charSetMatcher("")
int0 = strBuilder3.lastIndexOf(strMatcher0, 3633)
stringBuffer0 = strBuilder4.toStringBuffer()
int1 = strBuilder5.indexOf(strMatcher0)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.replace(483, 3633, "hJ6fU")
} catch(Throwable t) {
verifyOracleException(t)

# Test 1107
# --- translated method: test1107 ---
strBuilder0 = StrBuilder(0)
int0 = strBuilder0.indexOf(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), (-1151))
strBuilder1 = strBuilder0.deleteFirst('H')
boolean0 = strBuilder0.startsWith("I`M6@Ya<R{(fw?}0$j|")
strTokenizer0 = strBuilder0.asTokenizer()
strBuilder2 = strBuilder0.replaceFirst('y', 'y')
strBuilder3 = strBuilder2.clear()
strBuilder4 = strBuilder3.append(False)
charArray0 = new char[0]
strBuilder5 = strBuilder1.insert(0, charArray0)
string0 = ""
strBuilder6 = strBuilder0.replaceAll("=yDkb@5[mr>K(p|'V%X", "")
int1 = strBuilder6.lastIndexOf(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), 3633)
stringBuffer0 = strBuilder1.toStringBuffer()
strBuilder7 = strBuilder1.append(JDouble(0))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1151
strBuilder7.toCharArray((-1151), (-1151))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1043
# --- translated method: test1043 ---
strBuilder0 = StrBuilder(0)
strMatcher_NoMatcher0 = NoMatcher()
int0 = 308
strBuilder1 = StrBuilder(0)
strBuilder2 = strBuilder1.deleteFirst(JObject(None, JClass("java.lang.String")))
strBuilder3 = strBuilder2.setLength(238)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = StrBuilder("/JFc+P4mv")
strBuilder5 = StrBuilder()
strBuilder6 = strBuilder5.deleteAll("/JFc+P4mv")
strBuilder7 = StrBuilder(833)
string0 = strBuilder5.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder2.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher(" }]T")
string1 = "z3M5LRK}O~1I"
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder6.replace(JObject(None, JClass("org.apache.commons.lang.text.StrMatcher")), "z3M5LRK}O~1I", 20, 63, (-1649))
} catch(Throwable t) {
verifyOracleException(t)

# Test 4144
# --- translated method: test4144 ---
strBuilder0 = StrBuilder("ws")
strBuilder1 = strBuilder0.insert(0, JObject("ws", JClass("java.lang.Object")))
strBuilder2 = strBuilder1.deleteAll("ws")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder2.replaceAll("ws", "^@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 4678
# --- translated method: test4678 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.insert(0, JObject("ws", JClass("java.lang.Object")))
strBuilder2 = StrBuilder("")
strBuilder3 = strBuilder2.minimizeCapacity()
boolean0 = strBuilder0.equals(strBuilder2)
writer0 = strBuilder0.asWriter()
strMatcher_NoMatcher0 = NoMatcher()
strBuilder4 = StrBuilder("")
strBuilder5 = strBuilder4.append(JDouble(0))
strBuilder6 = strBuilder3.append('{')
int0 = strBuilder2.indexOf("")
linkedList0 = LinkedList()
strBuilder7 = StrBuilder()
strBuilder8 = strBuilder7.deleteAll("")
strBuilder9 = strBuilder5.deleteFirst("")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder5.substring(3816)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1854
# --- translated method: test1854 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strBuilder1 = strBuilder0.setLength(32)
strBuilder2 = StrBuilder("StrTokenizer[not tokenized yet]")
strBuilder3 = strBuilder2.minimizeCapacity()
boolean0 = strBuilder3.equals(strBuilder0)
strBuilder4 = strBuilder3.insert(0, 0)
strMatcher0 = StrMatcher.noneMatcher()
strBuilder5 = strBuilder1.deleteFirst(strMatcher0)
strBuilder6 = strBuilder0.append(JDouble(0))
char0 = '\\'
strBuilder7 = strBuilder6.append('\\')
strBuilder8 = strBuilder0.deleteAll("}4")
strBuilder_StrBuilderWriter0 = strBuilder2.StrBuilderWriter()
string1 = None
strBuilder_StrBuilderWriter0.write(JObject(None, JClass("java.lang.String")), 0, 0)
strBuilder_StrBuilderWriter1 = strBuilder8.StrBuilderWriter()
strBuilder_StrBuilderWriter1.write(JObject(None, JClass("java.lang.String")))
collection0 = None
int0 = 931
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -435
strBuilder4.insert((-435), (char[]) None, 1082, 2)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1674
# --- translated method: test1674 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strBuilder1 = StrBuilder(32)
strBuilder2 = strBuilder1.setLength(32)
strBuilder3 = strBuilder0.deleteAll("1.3")
strBuilder4 = strBuilder1.deleteFirst(JObject(None, JClass("java.lang.String")))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.substring(3816)
} catch(Throwable t) {
verifyOracleException(t)

# Test 573
# --- translated method: test573 ---
strBuilder0 = StrBuilder("P&o|N]#=w*z")
strBuilder1 = strBuilder0.replaceFirst("P&o|N]#=w*z", "P&o|N]#=w*z")
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[0] = JObject(strBuilder1, JClass("java.lang.Object"))
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.cloneReset()
objectArray0[1] = object0
objectArray0[2] = JObject("P&o|N]#=w*z", JClass("java.lang.Object"))
objectArray0[3] = JObject(strBuilder1, JClass("java.lang.Object"))
strMatcher0 = strBuilder_StrBuilderTokenizer0.getQuoteMatcher()
int0 = strBuilder0.indexOf(strMatcher0, 0)
objectArray0[4] = JObject("P&o|N]#=w*z", JClass("java.lang.Object"))
strBuilder2 = strBuilder0.appendWithSeparators(objectArray0, ">66EVUj2gX$_?kyG")
strBuilder3 = strBuilder1.appendWithSeparators(JObject(None, JClass("java.util.Collection")), "?V")
strBuilder4 = strBuilder0.insert(0, 'L')
strMatcher1 = StrMatcher.spaceMatcher()
strBuilder5 = strBuilder0.deleteAll(strMatcher1)
int1 = strBuilder0.length()
strBuilder6 = StrBuilder(301)
strBuilder_StrBuilderWriter0 = strBuilder6.StrBuilderWriter()
strBuilder_StrBuilderWriter0.flush()
strBuilder7 = strBuilder6.replaceFirst('3', '{')
strBuilder8 = strBuilder4.deleteAll_original("P&o|N]#=w*z")
charArray0 = new char[9]
charArray0[0] = 'L'
charArray0[1] = '3'
charArray0[2] = 'L'
charArray0[3] = '{'
charArray0[4] = '3'
charArray0[5] = 't'
charArray0[6] = 'L'
charArray0[7] = 'L'
charArray0[8] = 'L'
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
strBuilder_StrBuilderTokenizer0.tokenize(charArray0, 0, 324)
} catch(Throwable t) {
verifyOracleException(t)

# Test 477
# --- translated method: test477 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.replaceFirst("2XTMP',j", "2XTMP',j")
charArray0 = new char[8]
charArray0[0] = '\''
charArray0[1] = '-'
charArray0[2] = '+'
charArray0[3] = 'z'
charArray0[4] = ' '
charArray0[5] = 'Z'
charArray0[6] = 'c'
charArray0[7] = 's'
strMatcher_TrimMatcher0 = TrimMatcher()
strBuilder2 = strBuilder0.deleteFirst(JObject(strMatcher_TrimMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")))
strMatcher0 = StrMatcher.trimMatcher()
strBuilder3 = strBuilder1.deleteFirst(strMatcher0)
int0 = 8
strBuilder4 = strBuilder3.appendPadding(8, '-')
strBuilder5 = strBuilder4.replaceFirst("Windows 9", "org.apache.commons.lang.text.StrBuilder")
int1 = (-391)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# Invalid startIndex: 32
strBuilder5.append(charArray0, (-391), 32)
} catch(Throwable t) {
verifyOracleException(t)

# Test 453
# --- translated method: test453 ---
strBuilder0 = StrBuilder("/\"]-UYnqg[")
strBuilder1 = strBuilder0.deleteAll_original("/\"]-UYnqg[")
int0 = (-5003)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -5003
strBuilder0.insert((-5003), True)
} catch(Throwable t) {
verifyOracleException(t)

# Test 69
# --- translated method: test69 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strMatcher_CharMatcher0 = CharMatcher('n')
charArray0 = new char[3]
charArray0[0] = 'n'
charArray0[1] = 'n'
strBuilder1 = strBuilder0.append(JFloat(2569.69))
charArray0[2] = 'n'
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
boolean0 = strBuilder0.contains(JObject(strMatcher_CharMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")))
boolean1 = strBuilder_StrBuilderReader0.ready()
strBuilder2 = StrBuilder("S $b")
strBuilder3 = strBuilder2.minimizeCapacity()
boolean2 = strBuilder0.equals(strBuilder2)
strBuilder4 = strBuilder3.insert(0, 0)
strBuilder5 = strBuilder4.deleteFirst(strMatcher0)
strBuilder6 = strBuilder2.append(752.64)
strBuilder7 = strBuilder2.append('\\')
strBuilder8 = strBuilder3.deleteAll("S $b")
strBuilder_StrBuilderWriter0 = strBuilder3.StrBuilderWriter()
strBuilder_StrBuilderWriter0.write("S $b")
collection0 = None
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 931
strBuilder2.insert(931, charArray0, 0, (-1169))
} catch(Throwable t) {
verifyOracleException(t)

# Test 57
# --- translated method: test57 ---
strBuilder0 = StrBuilder("h&U)PxRY")
strBuilder1 = strBuilder0.clear()
int0 = 0
charArray0 = new char[4]
charArray0[0] = 'n'
charArray0[1] = '8'
charArray0[2] = 'D'
charArray0[3] = '}'
strBuilder2 = strBuilder0.append(charArray0, 0, 0)
strMatcher0 = StrMatcher.singleQuoteMatcher()
strBuilder3 = strBuilder2.replaceAll(strMatcher0, "h&U)PxRY")
strBuilder4 = strBuilder0.appendFixedWidthPadRight(0, 0, 'k')
strBuilder5 = strBuilder4.deleteFirst('D')
strBuilder6 = strBuilder5.appendFixedWidthPadRight(JObject("h&U, JClass("java.lang.Object")))PxRY", 2362, '}')
strBuilder7 = strBuilder5.setNullText("h&U)PxRY")
strBuilder8 = strBuilder7.appendNewLine()
int1 = 0
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder4.append("", (-164), 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 53
# --- translated method: test53 ---
strBuilder0 = StrBuilder("P&o|N]#=w*z")
strBuilder1 = strBuilder0.replaceFirst("", "P&o|N]#=w*z")
objectArray0 = JArray(JClass("java.lang.Object"))(5)
objectArray0[0] = JObject(strBuilder1, JClass("java.lang.Object"))
strBuilder_StrBuilderTokenizer0 = strBuilder1.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.cloneReset()
objectArray0[1] = object0
objectArray0[2] = JObject("P&o|N]#=w*z", JClass("java.lang.Object"))
objectArray0[3] = JObject(strBuilder1, JClass("java.lang.Object"))
strMatcher0 = strBuilder_StrBuilderTokenizer0.getQuoteMatcher()
int0 = strBuilder0.indexOf(strMatcher0, 0)
objectArray0[4] = JObject("", JClass("java.lang.Object"))
strBuilder2 = strBuilder0.appendWithSeparators(objectArray0, ">66EVUj2gX$_?kyG")
strBuilder3 = strBuilder1.appendWithSeparators(JObject(None, JClass("java.util.Collection")), "?V")
strBuilder4 = strBuilder0.insert(0, 'L')
strMatcher1 = StrMatcher.spaceMatcher()
strBuilder5 = strBuilder0.deleteAll(strMatcher1)
int1 = strBuilder0.length()
strBuilder6 = StrBuilder(301)
strBuilder_StrBuilderWriter0 = strBuilder6.StrBuilderWriter()
strBuilder_StrBuilderWriter0.flush()
strBuilder7 = strBuilder6.replaceFirst('3', '{')
strBuilder8 = strBuilder4.deleteAll_original("")
charArray0 = new char[9]
charArray0[0] = 'L'
charArray0[1] = '3'
charArray0[2] = 'L'
charArray0[3] = '{'
charArray0[4] = '3'
charArray0[5] = 't'
charArray0[6] = 'L'
charArray0[7] = 'L'
charArray0[8] = 'L'
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
strBuilder_StrBuilderTokenizer0.tokenize(charArray0, 0, 324)
} catch(Throwable t) {
verifyOracleException(t)

# Test 51
# --- translated method: test51 ---
strBuilder0 = StrBuilder(346)
strBuilder1 = strBuilder0.append((JLong(-2895)))
int0 = 0
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder0.validateRange(346, 0)
} catch(Throwable t) {
verifyOracleException(t)

# Test 21
# --- translated method: test21 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]")
strBuilder3 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]")
string1 = strBuilder0.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder3.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher("StrTokenizer[not tokenized yet]")
strBuilder5 = strBuilder3.replace(JObject(strMatcher_StringMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "Invalid offset: ", 117, 3832, 117)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("StrTokenizer[not tokenized yet]", 3832, (-1419))
} catch(Throwable t) {
verifyOracleException(t)

# Test 18
# --- translated method: test18 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strBuilder1 = strBuilder0.setLength(32)
strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW")
strBuilder3 = strBuilder2.deleteFirst("_`sM 7'}LmkW")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.substring(273)
} catch(Throwable t) {
verifyOracleException(t)

# Test 6
# --- translated method: test6 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
charArray0 = new char[0]
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
strBuilder3 = strBuilder1.deleteFirst(strMatcher0)
strBuilder4 = strBuilder1.deleteAll("(Fs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder4.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3
# --- translated method: test3 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strBuilder1 = strBuilder0.setLength(32)
strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW")
charArray0 = new char[0]
strBuilder2.buffer = charArray0
string1 = strBuilder2.midString((-1334), (-1334))
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder3 = strBuilder1.deleteAll("]ED")
strBuilder_StrBuilderReader0.close()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -328
strBuilder1.charAt((-328))
} catch(Throwable t) {
verifyOracleException(t)

# Test 6
# --- translated method: test6_dup1 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
charArray0 = new char[0]
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
strBuilder3 = strBuilder1.deleteFirst(strMatcher0)
strBuilder4 = strBuilder1.deleteAll("(Fs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder4.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3
# --- translated method: test3 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strBuilder1 = strBuilder0.setLength(32)
strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW")
charArray0 = new char[0]
strBuilder2.buffer = charArray0
string1 = strBuilder2.midString((-1334), (-1334))
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder3 = strBuilder1.deleteAll("]ED")
strBuilder_StrBuilderReader0.close()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -328
strBuilder1.charAt((-328))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1007
# --- translated method: test1007 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = strBuilder1.deleteAll("(Fs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder2.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3104
# --- translated method: test3104 ---
strBuilder0 = StrBuilder(32)
strBuilder1 = strBuilder0.setLength(32)
string0 = strBuilder0.midString(5, 4)
strBuilder2 = strBuilder1.deleteAll("\u0000\u0000\u0000\u0000")
int0 = strBuilder2.indexOf("\u0000\u0000\u0000\u0000")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
strBuilder1.insert((-1), 5)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1243
# --- translated method: test1243 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = strBuilder1.deleteAll("(Fs")
strBuilder3 = strBuilder2.deleteAll(")")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 1717
strBuilder0.insert(1717, JFloat(0.0))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1216
# --- translated method: test1216 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strBuilder1 = strBuilder0.setLength(32)
strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW")
charArray0 = new char[0]
strBuilder2.buffer = charArray0
string1 = strBuilder2.midString((-1334), (-1334))
strBuilder3 = strBuilder0.deleteAll(">{{-YB(j?%7SXi&")
strBuilder4 = StrBuilder()
strBuilder5 = new StrBuilder(">{{-YB(j?%7SXi&")
int0 = strBuilder5.indexOf('Q')
strBuilder6 = strBuilder0.replaceFirst("t%nS.ID&lJ@b]^]a^^N", "t%nS.ID&lJ@b]^]a^^N")
int1 = strBuilder3.indexOf("", (-1))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
strBuilder0.insert(18, True)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1020
# --- translated method: test1020 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder1.deleteAll("(Fs")
strBuilder4 = strBuilder1.deleteFirst("HP-UX")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -242
strBuilder2.substring((-242))
} catch(Throwable t) {
verifyOracleException(t)

# Test 624
# --- translated method: test624 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
int0 = 808
stringBuffer0 = StringBuffer(808)
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder1.deleteFirst(JObject(None, JClass("java.lang.String")))
strTokenizer0 = strBuilder2.asTokenizer()
strBuilder3 = StrBuilder("po[#9kC90G")
string0 = strBuilder1.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher("")
charArray0 = new char[3]
charArray0[0] = 'W'
charArray0[1] = 'c'
charArray0[2] = 'c'
int1 = 2444
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# Invalid startIndex: 2444
strBuilder_StrBuilderWriter0.write(charArray0, 808, 2444)
} catch(Throwable t) {
verifyOracleException(t)

# Test 99
# --- translated method: test99 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
charArray0 = new char[9]
charArray0[0] = ']'
charArray0[1] = 'u'
charArray0[2] = '?'
charArray0[3] = '5'
strBuilder_StrBuilderWriter0.write(0)
charArray0[4] = '/'
charArray0[5] = 'g'
char0 = 'T'
strBuilder1 = strBuilder0.append("KL#]P'3+:oq04}")
int0 = 1173
string0 = "org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer"
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 1173
strBuilder1.insert(1173, "org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
} catch(Throwable t) {
verifyOracleException(t)

# Test 37
# --- translated method: test37 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.deleteAll_original("org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
strBuilder2 = strBuilder0.append(JFloat(5710.36))
strBuilder3 = strBuilder1.insert(0, JObject("org.apache.commons.lang.text.StrBuilder$StrBuilderReader", JClass("java.lang.Object")))
int0 = (-1727)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1727
strBuilder3.delete((-1727), (-1727))
} catch(Throwable t) {
verifyOracleException(t)

# Test 12
# --- translated method: test12 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
charArray0 = new char[0]
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
strBuilder3 = strBuilder1.deleteFirst(strMatcher0)
strBuilder4 = strBuilder1.deleteAll("(Fs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder4.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 9
# --- translated method: test9 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]")
strBuilder3 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]")
string1 = strBuilder0.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder3.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher("StrTokenizer[not tokenized yet]")
strBuilder5 = strBuilder3.replace(JObject(strMatcher_StringMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "Invalid offset: ", 117, 3832, 117)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("StrTokenizer[not tokenized yet]", 3832, (-1419))
} catch(Throwable t) {
verifyOracleException(t)

# Test 6
# --- translated method: test6 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strBuilder1 = strBuilder0.setLength(32)
strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW")
strBuilder3 = strBuilder2.deleteFirst("_`sM 7'}LmkW")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.substring(273)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3
# --- translated method: test3 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strBuilder1 = strBuilder0.setLength(32)
strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW")
charArray0 = new char[0]
strBuilder2.buffer = charArray0
string1 = strBuilder2.midString((-1334), (-1334))
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder3 = strBuilder1.deleteAll("]ED")
strBuilder_StrBuilderReader0.close()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -328
strBuilder1.charAt((-328))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1216
# --- translated method: test1216 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strBuilder1 = strBuilder0.setLength(32)
strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW")
charArray0 = new char[0]
strBuilder2.buffer = charArray0
string1 = strBuilder2.midString((-1334), (-1334))
strBuilder3 = strBuilder0.deleteAll(">{{-YB(j?%7SXi&")
strBuilder4 = StrBuilder()
strBuilder5 = new StrBuilder(">{{-YB(j?%7SXi&")
int0 = strBuilder5.indexOf('Q')
strBuilder6 = strBuilder0.replaceFirst("t%nS.ID&lJ@b]^]a^^N", "t%nS.ID&lJ@b]^]a^^N")
int1 = strBuilder3.indexOf("", (-1))
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
strBuilder0.insert(18, True)
} catch(Throwable t) {
verifyOracleException(t)

# Test 1020
# --- translated method: test1020 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder1.deleteAll("(Fs")
strBuilder4 = strBuilder1.deleteFirst("HP-UX")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -242
strBuilder2.substring((-242))
} catch(Throwable t) {
verifyOracleException(t)

# Test 624
# --- translated method: test624 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
int0 = 808
stringBuffer0 = StringBuffer(808)
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder1.deleteFirst(JObject(None, JClass("java.lang.String")))
strTokenizer0 = strBuilder2.asTokenizer()
strBuilder3 = StrBuilder("po[#9kC90G")
string0 = strBuilder1.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher("")
charArray0 = new char[3]
charArray0[0] = 'W'
charArray0[1] = 'c'
charArray0[2] = 'c'
int1 = 2444
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# Invalid startIndex: 2444
strBuilder_StrBuilderWriter0.write(charArray0, 808, 2444)
} catch(Throwable t) {
verifyOracleException(t)

# Test 99
# --- translated method: test99 ---
strBuilder0 = StrBuilder()
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
charArray0 = new char[9]
charArray0[0] = ']'
charArray0[1] = 'u'
charArray0[2] = '?'
charArray0[3] = '5'
strBuilder_StrBuilderWriter0.write(0)
charArray0[4] = '/'
charArray0[5] = 'g'
char0 = 'T'
strBuilder1 = strBuilder0.append("KL#]P'3+:oq04}")
int0 = 1173
string0 = "org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer"
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 1173
strBuilder1.insert(1173, "org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer")
} catch(Throwable t) {
verifyOracleException(t)

# Test 37
# --- translated method: test37 ---
strBuilder0 = StrBuilder("")
strBuilder1 = strBuilder0.deleteAll_original("org.apache.commons.lang.text.StrBuilder$StrBuilderReader")
strBuilder2 = strBuilder0.append(JFloat(5710.36))
strBuilder3 = strBuilder1.insert(0, JObject("org.apache.commons.lang.text.StrBuilder$StrBuilderReader", JClass("java.lang.Object")))
int0 = (-1727)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1727
strBuilder3.delete((-1727), (-1727))
} catch(Throwable t) {
verifyOracleException(t)

# Test 12
# --- translated method: test12 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
charArray0 = new char[0]
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
strBuilder3 = strBuilder1.deleteFirst(strMatcher0)
strBuilder4 = strBuilder1.deleteAll("(Fs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder4.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 9
# --- translated method: test9 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]")
strBuilder3 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]")
string1 = strBuilder0.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder3.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher("StrTokenizer[not tokenized yet]")
strBuilder5 = strBuilder3.replace(JObject(strMatcher_StringMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "Invalid offset: ", 117, 3832, 117)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("StrTokenizer[not tokenized yet]", 3832, (-1419))
} catch(Throwable t) {
verifyOracleException(t)

# Test 6
# --- translated method: test6 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strBuilder1 = strBuilder0.setLength(32)
strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW")
strBuilder3 = strBuilder2.deleteFirst("_`sM 7'}LmkW")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.substring(273)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3
# --- translated method: test3 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strBuilder1 = strBuilder0.setLength(32)
strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW")
charArray0 = new char[0]
strBuilder2.buffer = charArray0
string1 = strBuilder2.midString((-1334), (-1334))
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder3 = strBuilder1.deleteAll("]ED")
strBuilder_StrBuilderReader0.close()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -328
strBuilder1.charAt((-328))
} catch(Throwable t) {
verifyOracleException(t)

# Test 12
# --- translated method: test12 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
charArray0 = new char[0]
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
strBuilder3 = strBuilder1.deleteFirst(strMatcher0)
strBuilder4 = strBuilder1.deleteAll("(Fs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder4.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 9
# --- translated method: test9 ---
strBuilder0 = StrBuilder(117)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
stringBuffer0 = StringBuffer(JObject("StrTokenizer[not tokenized yet]", JClass("CharSequence")))
strBuilder1 = strBuilder0.append(stringBuffer0)
strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]")
strBuilder3 = strBuilder1.setLength(3832)
strTokenizer0 = strBuilder1.asTokenizer()
strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]")
string1 = strBuilder0.getNewLineText()
strBuilder_StrBuilderWriter0 = strBuilder3.StrBuilderWriter()
strMatcher_StringMatcher0 = StringMatcher("StrTokenizer[not tokenized yet]")
strBuilder5 = strBuilder3.replace(JObject(strMatcher_StringMatcher0, JClass("org.apache.commons.lang.text.StrMatcher")), "Invalid offset: ", 117, 3832, 117)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# startIndex must be valid
strBuilder_StrBuilderWriter0.write("StrTokenizer[not tokenized yet]", 3832, (-1419))
} catch(Throwable t) {
verifyOracleException(t)

# Test 6
# --- translated method: test6 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strBuilder1 = strBuilder0.setLength(32)
strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW")
strBuilder3 = strBuilder2.deleteFirst("_`sM 7'}LmkW")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder1.substring(273)

# Test 2379
# --- translated method: test2379 ---
strBuilder0 = StrBuilder("ws")
strBuilder1 = strBuilder0.insert(0, JObject("ws", JClass("java.lang.Object")))
strBuilder2 = StrBuilder("ws")
strBuilder3 = strBuilder1.deleteAll("ws")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.replaceAll("ws", "^@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 15
# --- translated method: test15 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
strBuilder3 = strBuilder1.deleteAll("(Fs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2993
# --- translated method: test2993 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder1.size = 4
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.deleteAll("(Fs")
} catch(Throwable t) {
verifyOracleException(t)

# Test 4804
# --- translated method: test4804 ---
strBuilder0 = StrBuilder(3374)
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
charBuffer0 = CharBuffer.allocate(340)
writer0 = strBuilder_StrBuilderWriter0.append(JObject(charBuffer0, JClass("CharSequence")))
strBuilder_StrBuilderWriter1 = strBuilder0.StrBuilderWriter()
int0 = strBuilder0.indexOf("")
int1 = strBuilder0.indexOf("java.class.version", 57)
strBuilder1 = StrBuilder(1185)
strBuilder2 = StrBuilder()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 33
strBuilder2.insert(33, JDouble(0))
} catch(Throwable t) {
verifyOracleException(t)

# Test 4593
# --- translated method: test4593 ---
strBuilder0 = StrBuilder("ws")
strBuilder1 = strBuilder0.insert(0, JObject("ws", JClass("java.lang.Object")))
string0 = "*it5jM\\uhk!D "
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
writer0 = strBuilder_StrBuilderWriter0.append(JObject(string0, JClass("CharSequence")))
strBuilder_StrBuilderWriter1 = strBuilder0.StrBuilderWriter()
int0 = strBuilder0.indexOf("?s W")
strBuilder2 = strBuilder0.deleteAll(string0)
strBuilder3 = strBuilder0.deleteFirst("jc)C3#VvssNG>N:!!f_")
strMatcher_CharMatcher0 = CharMatcher('l')
strBuilder4 = StrBuilder()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 953
strBuilder4.charAt(953)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3786
# --- translated method: test3786 ---
strBuilder0 = StrBuilder("ws")
strBuilder1 = strBuilder0.insert(0, JObject("ws", JClass("java.lang.Object")))
int0 = strBuilder1.indexOf("&", 2)
strBuilder2 = StrBuilder(445)
strBuilder3 = StrBuilder()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 4
strBuilder3.insert(4, JDouble(445))
} catch(Throwable t) {
verifyOracleException(t)

# Test 3752
# --- translated method: test3752 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.append('%')
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder1.deleteAll(JObject(None, JClass("java.lang.String")))
int0 = strBuilder3.indexOf(JObject(None, JClass("java.lang.String")), (-1648))
strBuilder4 = StrBuilder(445)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
strBuilder1.insert((-1), JDouble(445))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1799
# --- translated method: test1799 ---
strBuilder0 = StrBuilder()
stringBuffer0 = StringBuffer("`")
strBuilder1 = StrBuilder("end < start")
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder1.deleteAll_original("end < start")
strBuilder4 = StrBuilder()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 32
strBuilder4.insert(32, JFloat(0.0))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1149
# --- translated method: test1149 ---
string0 = "M+%S9"
strBuilder0 = StrBuilder("M+%S9")
strBuilder1 = strBuilder0.replaceAll_original("M+%S9", "M+%S9")
stringBuffer0 = StringBuffer("`")
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
writer0 = strBuilder_StrBuilderWriter0.append(JObject("M+%S9", JClass("CharSequence")))
strBuilder_StrBuilderWriter1 = strBuilder1.StrBuilderWriter()
int0 = strBuilder1.indexOf("M+%S9")
strBuilder2 = strBuilder1.deleteCharAt(0)
strBuilder3 = strBuilder1.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
string1 = strBuilder_StrBuilderTokenizer0.getContent()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder2.delete(Integer.MAX_VALUE, Integer.MAX_VALUE)
} catch(Throwable t) {
verifyOracleException(t)

# Test 699
# --- translated method: test699 ---
string0 = "M+%S9"
strBuilder0 = StrBuilder("M+%S9")
strBuilder1 = strBuilder0.replaceAll_original("M+%S9", JObject(None, JClass("java.lang.String")))
stringBuffer0 = StringBuffer("`")
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
writer0 = strBuilder_StrBuilderWriter0.append(JObject("M+%S9", JClass("CharSequence")))
strBuilder_StrBuilderWriter1 = strBuilder1.StrBuilderWriter()
int0 = strBuilder1.indexOf(JObject(None, JClass("java.lang.String")))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
strBuilder1.deleteCharAt((-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 290
# --- translated method: test290 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.append('0')
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
charArray0 = new char[7]
charArray0[0] = '0'
charArray0[1] = '0'
charArray0[2] = '0'
charArray0[3] = '0'
char0 = 'I'
stringBuffer0 = StringBuffer("end < start")
writer0 = strBuilder_StrBuilderWriter0.append(JObject(stringBuffer0, JClass("CharSequence")))
charArray0[4] = 'I'
charArray0[5] = '0'
strBuilder_StrBuilderWriter1 = strBuilder0.StrBuilderWriter()
string0 = "os.name"
int0 = strBuilder1.indexOf("os.name")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
strBuilder1.deleteCharAt((-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 97
# --- translated method: test97 ---
strBuilder0 = StrBuilder()
collection0 = None
string0 = "}:`W\\aT\"A$O8"
strTokenizer0 = StrTokenizer.getTSVInstance("}:`WaT\"A$O8")
strBuilder1 = strBuilder0.appendWithSeparators(JObject(strTokenizer0, JClass("java.util.Iterator")), JObject(None, JClass("java.lang.String")))
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.cloneReset()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getDelimiterMatcher()
strBuilder2 = strBuilder0.replaceFirst(strMatcher0, "")
linkedList0 = None
linkedList0 = LinkedList((Collection<?>) None)
} catch(Throwable t) {
verifyOracleException(t)

# Test 15
# --- translated method: test15 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
strBuilder3 = strBuilder1.deleteAll("(Fs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder3.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 2993
# --- translated method: test2993 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder1.size = 4
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder1.deleteAll("(Fs")
} catch(Throwable t) {
verifyOracleException(t)

# Test 4804
# --- translated method: test4804 ---
strBuilder0 = StrBuilder(3374)
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
charBuffer0 = CharBuffer.allocate(340)
writer0 = strBuilder_StrBuilderWriter0.append(JObject(charBuffer0, JClass("CharSequence")))
strBuilder_StrBuilderWriter1 = strBuilder0.StrBuilderWriter()
int0 = strBuilder0.indexOf("")
int1 = strBuilder0.indexOf("java.class.version", 57)
strBuilder1 = StrBuilder(1185)
strBuilder2 = StrBuilder()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 33
strBuilder2.insert(33, JDouble(0))
} catch(Throwable t) {
verifyOracleException(t)

# Test 4593
# --- translated method: test4593 ---
strBuilder0 = StrBuilder("ws")
strBuilder1 = strBuilder0.insert(0, JObject("ws", JClass("java.lang.Object")))
string0 = "*it5jM\\uhk!D "
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
writer0 = strBuilder_StrBuilderWriter0.append(JObject(string0, JClass("CharSequence")))
strBuilder_StrBuilderWriter1 = strBuilder0.StrBuilderWriter()
int0 = strBuilder0.indexOf("?s W")
strBuilder2 = strBuilder0.deleteAll(string0)
strBuilder3 = strBuilder0.deleteFirst("jc)C3#VvssNG>N:!!f_")
strMatcher_CharMatcher0 = CharMatcher('l')
strBuilder4 = StrBuilder()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 953
strBuilder4.charAt(953)
} catch(Throwable t) {
verifyOracleException(t)

# Test 3786
# --- translated method: test3786 ---
strBuilder0 = StrBuilder("ws")
strBuilder1 = strBuilder0.insert(0, JObject("ws", JClass("java.lang.Object")))
int0 = strBuilder1.indexOf("&", 2)
strBuilder2 = StrBuilder(445)
strBuilder3 = StrBuilder()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 4
strBuilder3.insert(4, JDouble(445))
} catch(Throwable t) {
verifyOracleException(t)

# Test 3752
# --- translated method: test3752 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.append('%')
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder1.deleteAll(JObject(None, JClass("java.lang.String")))
int0 = strBuilder3.indexOf(JObject(None, JClass("java.lang.String")), (-1648))
strBuilder4 = StrBuilder(445)
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
strBuilder1.insert((-1), JDouble(445))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1799
# --- translated method: test1799 ---
strBuilder0 = StrBuilder()
stringBuffer0 = StringBuffer("`")
strBuilder1 = StrBuilder("end < start")
strBuilder2 = StrBuilder()
strBuilder3 = strBuilder1.deleteAll_original("end < start")
strBuilder4 = StrBuilder()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: 32
strBuilder4.insert(32, JFloat(0.0))
} catch(Throwable t) {
verifyOracleException(t)

# Test 1149
# --- translated method: test1149 ---
string0 = "M+%S9"
strBuilder0 = StrBuilder("M+%S9")
strBuilder1 = strBuilder0.replaceAll_original("M+%S9", "M+%S9")
stringBuffer0 = StringBuffer("`")
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
writer0 = strBuilder_StrBuilderWriter0.append(JObject("M+%S9", JClass("CharSequence")))
strBuilder_StrBuilderWriter1 = strBuilder1.StrBuilderWriter()
int0 = strBuilder1.indexOf("M+%S9")
strBuilder2 = strBuilder1.deleteCharAt(0)
strBuilder3 = strBuilder1.deleteAll(JObject(None, JClass("java.lang.String")))
strBuilder_StrBuilderTokenizer0 = strBuilder2.StrBuilderTokenizer()
string1 = strBuilder_StrBuilderTokenizer0.getContent()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# end < start
strBuilder2.delete(Integer.MAX_VALUE, Integer.MAX_VALUE)
} catch(Throwable t) {
verifyOracleException(t)

# Test 699
# --- translated method: test699 ---
string0 = "M+%S9"
strBuilder0 = StrBuilder("M+%S9")
strBuilder1 = strBuilder0.replaceAll_original("M+%S9", JObject(None, JClass("java.lang.String")))
stringBuffer0 = StringBuffer("`")
strBuilder_StrBuilderWriter0 = strBuilder1.StrBuilderWriter()
writer0 = strBuilder_StrBuilderWriter0.append(JObject("M+%S9", JClass("CharSequence")))
strBuilder_StrBuilderWriter1 = strBuilder1.StrBuilderWriter()
int0 = strBuilder1.indexOf(JObject(None, JClass("java.lang.String")))
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
strBuilder1.deleteCharAt((-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 290
# --- translated method: test290 ---
strBuilder0 = StrBuilder()
strBuilder1 = strBuilder0.append('0')
strBuilder_StrBuilderWriter0 = strBuilder0.StrBuilderWriter()
charArray0 = new char[7]
charArray0[0] = '0'
charArray0[1] = '0'
charArray0[2] = '0'
charArray0[3] = '0'
char0 = 'I'
stringBuffer0 = StringBuffer("end < start")
writer0 = strBuilder_StrBuilderWriter0.append(JObject(stringBuffer0, JClass("CharSequence")))
charArray0[4] = 'I'
charArray0[5] = '0'
strBuilder_StrBuilderWriter1 = strBuilder0.StrBuilderWriter()
string0 = "os.name"
int0 = strBuilder1.indexOf("os.name")
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -1
strBuilder1.deleteCharAt((-1))
} catch(Throwable t) {
verifyOracleException(t)

# Test 97
# --- translated method: test97 ---
strBuilder0 = StrBuilder()
collection0 = None
string0 = "}:`W\\aT\"A$O8"
strTokenizer0 = StrTokenizer.getTSVInstance("}:`WaT\"A$O8")
strBuilder1 = strBuilder0.appendWithSeparators(JObject(strTokenizer0, JClass("java.util.Iterator")), JObject(None, JClass("java.lang.String")))
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
object0 = strBuilder_StrBuilderTokenizer0.cloneReset()
strMatcher0 = strBuilder_StrBuilderTokenizer0.getDelimiterMatcher()
strBuilder2 = strBuilder0.replaceFirst(strMatcher0, "")
linkedList0 = None
linkedList0 = LinkedList((Collection<?>) None)

# Test 6
# --- translated method: test6_dup2 ---
strBuilder0 = new StrBuilder("(Fs")
strBuilder1 = strBuilder0.insert(0, JObject("(Fs"), JClass("java.lang.Object"))
strBuilder2 = new StrBuilder("(Fs")
charArray0 = new char[0]
strMatcher0 = StrMatcher.charSetMatcher(charArray0)
strBuilder3 = strBuilder1.deleteFirst(strMatcher0)
strBuilder4 = strBuilder1.deleteAll("(Fs")
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
strBuilder4.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx")
} catch(Throwable t) {
verifyOracleException(t)

# Test 3
# --- translated method: test3 ---
strBuilder0 = StrBuilder(32)
strBuilder_StrBuilderTokenizer0 = strBuilder0.StrBuilderTokenizer()
string0 = strBuilder_StrBuilderTokenizer0.toString()
strBuilder1 = strBuilder0.setLength(32)
strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW")
charArray0 = new char[0]
strBuilder2.buffer = charArray0
string1 = strBuilder2.midString((-1334), (-1334))
strBuilder_StrBuilderReader0 = strBuilder0.StrBuilderReader()
strBuilder3 = strBuilder1.deleteAll("]ED")
strBuilder_StrBuilderReader0.close()
# Undeclared exception: java.lang.StringIndexOutOfBoundsException
# String index out of range: -328
strBuilder1.charAt((-328))
} catch(Throwable t) {
verifyOracleException(t)

# Test 33
# --- translated method: test33 ---
int0 = 0
strBuilder0 = StrBuilder(0)
charArray0 = new char[3]
charArray0[0] = 'X'
charArray0[1] = 'V'
charArray0[2] = '#'
strBuilder0.buffer = charArray0
strBuilder1 = strBuilder0.append((JLong(-2930)))
strBuilder2 = strBuilder0.insert(0, JObject(strBuilder1, JClass("java.lang.Object")))
strBuilder3 = strBuilder0.deleteAll_original("")
strMatcher0 = StrMatcher.charMatcher('9')
# Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
# no message in exception (getMessage() returned null)
strBuilder3.replaceAll(strMatcher0, "VhJ#fCMwL*^==L")
} catch(Throwable t) {
verifyOracleException(t)
