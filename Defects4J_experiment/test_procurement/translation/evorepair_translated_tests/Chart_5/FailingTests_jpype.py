# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Chart_5\FailingTests.java

from java.beans import PropertyChangeListener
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
from java.math import BigInteger
from java.net import URL
from java.text import ChoiceFormat
from java.text import DateFormat
from java.text import DateFormatSymbols
from java.text import SimpleDateFormat
from java.time import Clock
from java.time import Instant
from java.time import LocalDate
from java.time import ZoneId
from java.time import ZoneOffset
from java.time import ZonedDateTime
from java.time.chrono import ChronoLocalDate
from java.time.chrono import HijrahDate
from java.time.chrono import MinguoDate
from java.time.temporal import ChronoUnit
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
from java.util import Locale
from java.util import Map
from java.util import Random
from java.util import Set
from java.util import SimpleTimeZone
from java.util import Stack
from java.util import TimeZone
from javax.swing import JButton
from javax.swing import JLayer
from javax.swing import JLayeredPane
from javax.swing import JToolBar
from javax.swing import JToolTip
from javax.swing.plaf import LayerUI
from javax.swing.plaf.basic import BasicLabelUI
from javax.swing.plaf.synth import SynthLabelUI
from javax.swing.plaf.synth import SynthRadioButtonMenuItemUI
from javax.swing.plaf.synth import SynthSplitPaneUI
from org.jfree.data.gantt import TaskSeriesCollection
from org.jfree.data.gantt import XYTaskDataset
from org.jfree.data.general import CombinedDataset
from org.jfree.data.general import SeriesChangeListener
from org.jfree.data.general import SeriesDataset
from org.jfree.data.statistics import DefaultBoxAndWhiskerCategoryDataset
from org.jfree.data.statistics import DefaultBoxAndWhiskerXYDataset
from org.jfree.data.statistics import SimpleHistogramBin
from org.jfree.data.statistics import SimpleHistogramDataset
from org.jfree.data.time import Day
from org.jfree.data.time import FixedMillisecond
from org.jfree.data.time import Hour
from org.jfree.data.time import Millisecond
from org.jfree.data.time import Minute
from org.jfree.data.time import Month
from org.jfree.data.time import Quarter
from org.jfree.data.time import RegularTimePeriod
from org.jfree.data.time import Second
from org.jfree.data.time import SerialDate
from org.jfree.data.time import SimpleTimePeriod
from org.jfree.data.time import SpreadsheetDate
from org.jfree.data.time import TimeSeries
from org.jfree.data.time import TimeSeriesDataItem
from org.jfree.data.time import Week
from org.jfree.data.time import Year
from org.jfree.data.xy import CategoryTableXYDataset
from org.jfree.data.xy import DefaultOHLCDataset
from org.jfree.data.xy import DefaultTableXYDataset
from org.jfree.data.xy import DefaultWindDataset
from org.jfree.data.xy import DefaultXYDataset
from org.jfree.data.xy import MatrixSeries
from org.jfree.data.xy import OHLCDataItem
from org.jfree.data.xy import XYBarDataset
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

# Test 3536
# --- translated method: test3536 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
arrayList0 = ArrayList()
xYSeries0.data = JObject(arrayList0, JClass("java.util.List"))
xYSeries0.add((-1303.0), 1336.113415183913, True)
xYSeries0.add((-694.86602785), JDouble(JLong(4)), False)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-694.86602785), 0.0)

# Test 2430
# --- translated method: test2430 ---
week0 = Week()
mockGregorianCalendar0 = GregorianCalendar()
xYSeries0 = XYSeries(mockGregorianCalendar0)
double0 = Double(1379.92335)
xYDataItem0 = xYSeries0.addOrUpdate(JObject(1, JClass("java.lang.Number")), JObject(double0, JClass("java.lang.Number")))
date0 = mockGregorianCalendar0.getGregorianChange()
simpleTimePeriod0 = SimpleTimePeriod(date0, date0)
object0 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object0)
mockDate0 = Date(1, 1, 1, 1, 1, 53)
xYSeries0.add(0.0, JObject(1, JClass("java.lang.Number")), False)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, 894.28765)

# Test 3549
# --- translated method: test3549 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
float0 = Float(0.0)
xYDataItem0 = xYSeries0.addOrUpdate(JObject(float0, JClass("java.lang.Number")), JObject(float0, JClass("java.lang.Number")))
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
date0 = simpleTimePeriod0.getEnd()
list0 = xYSeries0.getItems()
integer1 = JLayeredPane.POPUP_LAYER
xYSeries0.add(JObject(integer1, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(0.5, JObject(integer0, JClass("java.lang.Number")), True)
xYSeries0.fireSeriesChanged()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, 0.0)

# Test 3086
# --- translated method: test3086 ---
month0 = Month()
xYSeries0 = XYSeries(month0)
stack0 = Stack()
xYSeries0.data = JObject(stack0, JClass("java.util.List"))
integer0 = JLayeredPane.POPUP_LAYER
xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer0)
boolean0 = stack0.add(JObject(None, JClass("org.jfree.data.xy.XYDataItem")))
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")), True)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, 1.0)

# Test 1613
# --- translated method: test1613 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
xYDataItem0 = xYSeries0.addOrUpdate(1617.87, 1617.87)
integer0 = JLayeredPane.POPUP_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(None, JClass("java.lang.Number")), True)
date0 = simpleTimePeriod0.getEnd()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JDouble(JLong(4)), 2118.1264291322136)

# Test 2914
# --- translated method: test2914 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
float0 = Float(0.0)
xYDataItem0 = xYSeries0.addOrUpdate(JObject(float0, JClass("java.lang.Number")), JObject(float0, JClass("java.lang.Number")))
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
integer1 = JLayeredPane.POPUP_LAYER
xYSeries0.add(JObject(integer1, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(0.5, JObject(integer0, JClass("java.lang.Number")), True)
date0 = simpleTimePeriod0.getStart()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, 1589.77)

# Test 2168
# --- translated method: test2168 ---
month0 = Month()
xYSeries0 = XYSeries(month0)
stack0 = Stack()
integer0 = JLayeredPane.POPUP_LAYER
xYSeries0.add((-1.0), JObject(integer0, JClass("java.lang.Number")), True)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-1.0), Double.NEGATIVE_INFINITY)

# Test 3700
# --- translated method: test3700 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JDouble(JLong(4)), JDouble(JLong(4)))

# Test 1963
# --- translated method: test1963 ---
week0 = Week()
xYSeries0 = XYSeries(week0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
integer1 = JLayeredPane.POPUP_LAYER
object0 = Object()
simpleTimePeriod0 = SimpleTimePeriod(53, JLong(2299))
xYDataItem0 = xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(1, JClass("java.lang.Number")))
boolean0 = simpleTimePeriod0.equals(JObject(None, JClass("java.lang.Object")))
date0 = simpleTimePeriod0.getStart()
xYSeries0.add(JDouble(1), JObject(1, JClass("java.lang.Number")), False)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JDouble(1), 0.0)

# Test 1608
# --- translated method: test1608 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object0)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-1.0), (-1.0))

# Test 259
# --- translated method: test259 ---
month0 = Month()
xYSeries0 = XYSeries(month0)
stack0 = Stack()
xYSeries0.data = JObject(stack0, JClass("java.util.List"))
integer0 = JLayeredPane.POPUP_LAYER
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")), True)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, 1.0)

# Test 10880
# --- translated method: test10880 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
list0 = xYSeries0.getItems()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
object0 = xYSeries0.clone()
xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, False)
int0 = xYSeries0.getItemCount()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, (-1.0))

# Test 10573
# --- translated method: test10573 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
int0 = xYSeries0.getItemCount()
integer1 = JLayeredPane.POPUP_LAYER
xYSeries0.add(Double.POSITIVE_INFINITY, JObject(integer1, JClass("java.lang.Number")))
number0 = xYSeries0.getX(0)
xYSeries0.add(0.0, number0)
xYSeries0.add((-1849.31337140854), Double.POSITIVE_INFINITY, False)
int1 = xYSeries0.getItemCount()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-1849.31337140854), JDouble(3))

# Test 10179
# --- translated method: test10179 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, False)
int0 = xYSeries0.getItemCount()
integer1 = JLayeredPane.POPUP_LAYER
xYSeries0.add(Double.POSITIVE_INFINITY, JObject(integer1, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
defaultBoxAndWhiskerXYDataset0 = DefaultBoxAndWhiskerXYDataset(integer0)
xYSeries1.addChangeListener(defaultBoxAndWhiskerXYDataset0)
boolean0 = simpleTimePeriod0.equals(xYSeries1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, Double.POSITIVE_INFINITY)

# Test 9995
# --- translated method: test9995 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
list0 = xYSeries0.getItems()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, False)
int0 = xYSeries0.getItemCount()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, (-0.0432853856821539))

# Test 8773
# --- translated method: test8773 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.POPUP_LAYER
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
date0 = simpleTimePeriod0.getEnd()
xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, False)
date1 = simpleTimePeriod0.getStart()
int0 = xYSeries0.getItemCount()
integer1 = JLayeredPane.POPUP_LAYER
xYSeries0.add(Double.POSITIVE_INFINITY, JObject(integer1, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
boolean0 = simpleTimePeriod0.equals(xYSeries0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, JDouble(2))

# Test 8470
# --- translated method: test8470 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, False)
int0 = xYSeries0.getItemCount()
integer1 = JLayeredPane.POPUP_LAYER
object0 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, Double.POSITIVE_INFINITY)

# Test 8466
# --- translated method: test8466 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
list0 = xYSeries0.getItems()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, False)
int0 = xYSeries0.getItemCount()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, (-1.0))

# Test 7985
# --- translated method: test7985 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, False)
int0 = xYSeries0.getItemCount()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, (-1.0))

# Test 7841
# --- translated method: test7841 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.POPUP_LAYER
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
date0 = simpleTimePeriod0.getEnd()
xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, False)
int0 = xYSeries0.getItemCount()
integer1 = JLayeredPane.POPUP_LAYER
xYSeries0.add(Double.POSITIVE_INFINITY, JObject(integer1, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
boolean0 = simpleTimePeriod0.equals(xYSeries0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, JDouble(2))

# Test 4627
# --- translated method: test4627 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, False)
int0 = xYSeries0.getItemCount()
integer1 = JLayeredPane.POPUP_LAYER
xYSeries0.add(Double.POSITIVE_INFINITY, JObject(integer1, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, Double.POSITIVE_INFINITY)

# Test 11317
# --- translated method: test11317 ---
millisecond0 = Millisecond()
xYSeries0 = XYSeries(millisecond0)
xYSeries0.add(JDouble(999), (-1162.6887), True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(JDouble(1), JObject(999, JClass("java.lang.Number")))
number0 = xYSeries0.getX(1)
object0 = xYSeries0.clone()
xYDataItem0 = xYSeries0.addOrUpdate((-1162.6887), JDouble(1))
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
xYDataItem1 = xYSeries0.addOrUpdate(JDouble(0), 1.7976931348623157E308)
int1 = xYSeries0.hashCode()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, 0.0)

# Test 8715
# --- translated method: test8715 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
xYDataItem0 = xYSeries0.addOrUpdate((-684.969308), 0.0)
xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, False)
int0 = xYSeries0.getItemCount()
xYSeries0.add(Double.POSITIVE_INFINITY, JObject(integer0, JClass("java.lang.Number")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, Double.POSITIVE_INFINITY)

# Test 7905
# --- translated method: test7905 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, False)
object0 = Object()
object1 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object1)
list0 = xYSeries0.getItems()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(Double.POSITIVE_INFINITY, 1.0)

# Test 10592
# --- translated method: test10592 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(number0, JObject(integer0, JClass("java.lang.Number")))

# Test 9784
# --- translated method: test9784 ---
millisecond0 = Millisecond()
xYSeries0 = XYSeries(millisecond0)
xYSeries0.add(JDouble(0), JDouble(999), True)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, JDouble(999))

# Test 2749
# --- translated method: test2749 ---
millisecond0 = Millisecond()
xYSeries0 = XYSeries(millisecond0)
xYDataItem0 = xYSeries0.addOrUpdate(0.0, JDouble(999))
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
xYDataItem1 = xYSeries0.remove(0)
xYSeries0.add(xYDataItem1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JDouble(0), 4285.0)

# Test 1350
# --- translated method: test1350 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
date0 = simpleTimePeriod0.getEnd()
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
xYSeries2 = XYSeries(integer0, True, False)
xYSeries3 = xYSeries1.createCopy(2, 1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(number0, number0)

# Test 423
# --- translated method: test423 ---
second0 = Second()
xYSeries0 = XYSeries(second0, True)
stack0 = Stack()
xYSeries1 = XYSeries(second0, True, True)
xYSeries2 = xYSeries1.createCopy((-985), 59)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Null 'x' argument.
xYSeries2.addOrUpdate(JObject(None, JClass("java.lang.Number")), JObject(0, JClass("java.lang.Number")))

# Test 3
# --- translated method: test3 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object0)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-1.0), (-1.0))

# Test 13959
# --- translated method: test13959 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.ONE
mockGregorianCalendar0 = GregorianCalendar((-1), (-1), 1896, (-2847), (-2847))
year0 = Year((-773))
regularTimePeriod0 = year0.previous()
xYDataItem0 = xYSeries0.addOrUpdate(2.0, JDouble((-773)))
object0 = Object()
xYSeries0.add(0.0, 1.0, True)
boolean0 = xYSeries0.equals(year0)
xYDataItem1 = xYSeries0.addOrUpdate((-1.7976931348623157E308), 901.1961609315873)
xYDataItem2 = xYSeries0.addOrUpdate(JObject(9999, JClass("java.lang.Number")), JObject(bigInteger0, JClass("java.lang.Number")))
xYDataItem3 = xYSeries0.addOrUpdate(JObject((-9999), JClass("java.lang.Number")), JObject(9999, JClass("java.lang.Number")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JObject((-9999), JClass("java.lang.Number")), JObject((-9999), JClass("java.lang.Number")))

# Test 13930
# --- translated method: test13930 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(0.0, 0.0, True)
fileSystemHandling0 = FileSystemHandling()
xYSeries0.add(793.819, 0.0, True)
date0 = simpleTimePeriod0.getEnd()
xYDataItem0 = xYSeries0.addOrUpdate(170.8311510346279, (-1335.5550660778981))
xYSeries0.add(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, 170.8311510346279)

# Test 13295
# --- translated method: test13295 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.ONE
bigInteger1 = BigInteger.ZERO
short0 = bigInteger0.shortValueExact()
date0 = simpleTimePeriod0.getEnd()
xYDataItem0 = xYSeries0.addOrUpdate((-1055.7181342), 0.0)
long0 = bigInteger0.longValue()
bigInteger2 = BigInteger.ONE
xYDataItem1 = xYSeries0.addOrUpdate_orig(bigInteger2, bigInteger0)
boolean0 = xYSeries0.equals(date0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JObject(bigInteger0, JClass("java.lang.Number")), JObject(bigInteger0, JClass("java.lang.Number")))

# Test 13892
# --- translated method: test13892 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(0.0, 0.0, False)
xYDataItem0 = xYSeries0.addOrUpdate((-2323.99771), (-248.71336558454962))
xYDataItem1 = xYSeries0.addOrUpdate_orig(integer0, integer0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-2323.99771), (-248.71336558454962))

# Test 13844
# --- translated method: test13844 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(0.0, 0.0, True)
xYDataItem0 = xYSeries0.addOrUpdate((-2323.99771), (-248.71336558454962))
xYSeries0.add(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-2323.99771), 0.0)

# Test 13788
# --- translated method: test13788 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
bigInteger0 = BigInteger.TEN
short0 = bigInteger0.shortValueExact()
date0 = simpleTimePeriod0.getEnd()
xYDataItem0 = xYSeries0.addOrUpdate(JDouble(JShort(10)), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JDouble(JShort(10)), JDouble(JShort(10)))

# Test 13764
# --- translated method: test13764 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
xYSeries2 = JObject(xYSeries1.clone(), JClass("org.jfree.data.xy.XYSeries"))
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-1.0), (-1.0))

# Test 13738
# --- translated method: test13738 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.ONE
short0 = bigInteger0.shortValueExact()
short1 = bigInteger0.shortValueExact()
xYDataItem0 = xYSeries0.addOrUpdate(873.31541, 0.0)
xYDataItem1 = xYSeries0.addOrUpdate_orig(bigInteger0, bigInteger0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(873.31541, (-1.0))

# Test 13682
# --- translated method: test13682 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(0.0, 0.0, True)
int0 = xYSeries0.getItemCount()
xYSeries0.setDescription("A(Es`8uay=|+E4wum")
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
bigInteger0 = BigInteger.ZERO
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, (-710.4))

# Test 13652
# --- translated method: test13652 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
date0 = simpleTimePeriod0.getEnd()
xYDataItem0 = xYSeries0.addOrUpdate(4015.47542, Double.NaN)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(Double.NaN, (-1.0))

# Test 13606
# --- translated method: test13606 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(0.0, 0.0, True)
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYDataItem0 = xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), number0)
boolean0 = simpleTimePeriod0.equals(xYSeries0)
xYDataItem1 = xYSeries0.addOrUpdate((-1.0), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
categoryTableXYDataset1 = CategoryTableXYDataset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, 0.0)

# Test 13480
# --- translated method: test13480 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.TEN
boolean0 = bigInteger0.testBit(1494)
short0 = bigInteger0.shortValueExact()
xYDataItem0 = xYSeries0.addOrUpdate(1.0, JDouble(JShort(10)))
xYDataItem1 = xYSeries0.addOrUpdate_orig(bigInteger0, bigInteger0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JDouble(JShort(10)), 1.0)

# Test 13467
# --- translated method: test13467 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.ONE
mockGregorianCalendar0 = GregorianCalendar((-1), (-1), 1896, (-2847), (-2847))
bigInteger1 = bigInteger0.pow(1896)
year0 = Year()
regularTimePeriod0 = year0.previous()
xYDataItem0 = xYSeries0.addOrUpdate(2.0, JDouble((-773)))
object0 = Object()
xYSeries0.add(0.0, 1.0, True)
boolean0 = xYSeries0.equals(year0)
xYDataItem1 = xYSeries0.addOrUpdate((-1.7976931348623157E308), 901.1961609315873)
xYDataItem2 = xYSeries0.addOrUpdate(JObject(9999, JClass("java.lang.Number")), JObject(bigInteger0, JClass("java.lang.Number")))
boolean1 = xYSeries0.getAllowDuplicateXValues()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, 0.3434712138744977)

# Test 13195
# --- translated method: test13195 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.DEFAULT_LAYER
xYSeries0.add(0.5, JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-2256.89098070812), (-1.0), True)
xYSeries0.add(Double.NaN, 0.5, False)
int0 = xYSeries0.getItemCount()
xYSeries0.add(1821.1584632, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(0)
object0 = xYSeries0.clone()
xYSeries1 = xYSeries0.createCopy(978, 1)
xYDataItem0 = xYSeries1.addOrUpdate(number0, number0)
instant0 = Instant.ofEpochMilli(JLong(523))
zoneOffset0 = ZoneOffset.ofTotalSeconds(2917)
zonedDateTime0 = Instant.atZone(instant0, zoneOffset0)
minguoDate0 = MinguoDate.from_(zonedDateTime0)
boolean0 = simpleTimePeriod0.equals(minguoDate0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(169.528468741451, 0.0)

# Test 13079
# --- translated method: test13079 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.ONE
mockGregorianCalendar0 = GregorianCalendar((-1), (-1), 1896, (-2847), (-2847))
year0 = Year((-1))
regularTimePeriod0 = year0.previous()
xYDataItem0 = xYSeries0.addOrUpdate(2.0, JDouble((-773)))
object0 = Object()
xYSeries0.add(0.0, 1.0, True)
boolean0 = xYSeries0.equals(year0)
xYDataItem1 = xYSeries0.addOrUpdate((-1.7976931348623157E308), 901.1961609315873)
xYDataItem2 = xYSeries0.addOrUpdate(JObject(9999, JClass("java.lang.Number")), JObject(bigInteger0, JClass("java.lang.Number")))
boolean1 = xYSeries0.getAllowDuplicateXValues()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, 0.8)

# Test 13032
# --- translated method: test13032 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.TEN
short0 = bigInteger0.shortValueExact()
xYDataItem0 = xYSeries0.addOrUpdate(1.0, (-1.0))
xYDataItem1 = xYSeries0.addOrUpdate_orig(bigInteger0, bigInteger0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JDouble(JShort(10)), 1.0)

# Test 13029
# --- translated method: test13029 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.ONE
mockGregorianCalendar0 = GregorianCalendar((-1), (-1), 1896, (-2847), (-2847))
year0 = Year((-773))
regularTimePeriod0 = year0.previous()
xYDataItem0 = xYSeries0.addOrUpdate(2.0, JDouble((-773)))
string0 = bigInteger0.toString(0)
object0 = Object()
xYSeries0.add(0.0, 1.0, True)
boolean0 = xYSeries0.equals(year0)
xYDataItem1 = xYSeries0.addOrUpdate((-1.7976931348623157E308), 901.1961609315873)
xYDataItem2 = xYSeries0.addOrUpdate(JObject(9999, JClass("java.lang.Number")), JObject(bigInteger0, JClass("java.lang.Number")))
boolean1 = xYSeries0.getAllowDuplicateXValues()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, 0.8)

# Test 12918
# --- translated method: test12918 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(0.0, 0.0, True)
int0 = xYSeries0.getItemCount()
xYSeries0.setDescription("A(Es`8uay=|+E4wum")
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
bigInteger0 = BigInteger.ZERO
xYSeries0.add(0.5, JObject(bigInteger0, JClass("java.lang.Number")), False)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, (-710.4))

# Test 12912
# --- translated method: test12912 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(0.0, 0.0, True)
xYDataItem0 = xYSeries0.addOrUpdate((-2323.99771), (-248.71336558454962))
xYDataItem1 = xYSeries0.addOrUpdate_orig(integer0, integer0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-2323.99771), (-248.71336558454962))

# Test 12661
# --- translated method: test12661 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.TEN
short0 = bigInteger0.shortValueExact()
xYDataItem0 = xYSeries0.addOrUpdate(1.0, JDouble(JShort(10)))
xYDataItem1 = xYSeries0.addOrUpdate_orig(bigInteger0, bigInteger0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JDouble(JShort(10)), 1.0)

# Test 10314
# --- translated method: test10314 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(0.0, 0.0, True)
int0 = xYSeries0.getItemCount()
xYSeries0.setDescription("A(Es`8uay=|+E4wum")
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
bigInteger0 = BigInteger.ZERO
xYSeries0.add(0.5, JObject(bigInteger0, JClass("java.lang.Number")), False)
date0 = simpleTimePeriod0.getStart()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, (-710.4))

# Test 10234
# --- translated method: test10234 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.ONE
mockGregorianCalendar0 = GregorianCalendar((-1), (-1), 1896, (-2847), (-2847))
year0 = Year((-773))
regularTimePeriod0 = year0.previous()
xYDataItem0 = xYSeries0.addOrUpdate(2.0, JDouble((-773)))
object0 = Object()
xYSeries0.add(0.0, 1.0, True)
boolean0 = xYSeries0.equals(year0)
xYDataItem1 = xYSeries0.addOrUpdate((-1.7976931348623157E308), 901.1961609315873)
xYDataItem2 = xYSeries0.addOrUpdate(JObject(9999, JClass("java.lang.Number")), JObject(bigInteger0, JClass("java.lang.Number")))
boolean1 = xYSeries0.getAllowDuplicateXValues()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, 0.8)

# Test 3489
# --- translated method: test3489_dup1 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(0.0, 0.0, False)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(Double.NaN, JDouble(2))

# Test 8590
# --- translated method: test8590 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.TEN
short0 = bigInteger0.shortValueExact()
xYDataItem0 = xYSeries0.addOrUpdate(JDouble(JShort(10)), 1957.938853752229)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JObject(bigInteger0, JClass("java.lang.Number")), JObject(bigInteger0, JClass("java.lang.Number")))

# Test 11543
# --- translated method: test11543 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.ONE
integer0 = JLayeredPane.PALETTE_LAYER
xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer0)
xYDataItem1 = xYSeries0.addOrUpdate_orig(bigInteger0, integer0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))

# Test 9296
# --- translated method: test9296 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.TEN
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), (-1.0))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-1.0), (-1.0))

# Test 13234
# --- translated method: test13234 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.ZERO
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(bigInteger0, JClass("java.lang.Number")))

# Test 1385
# --- translated method: test1385 ---
week0 = Week(1800, 1800)
xYSeries0 = XYSeries(week0, False, True)
byteArray0 = JArrayJObject((5), JClass("JByte"))
byteArray0[0] = JByte(90)
byteArray0[1] = JByte(48)
byteArray0[2] = JByte(90)
byteArray0[3] = JByte(48)
byteArray0[4] = JByte(62)
bigInteger0 = BigInteger(byteArray0)
defaultWindDataset0 = DefaultWindDataset()
xYSeries1 = XYSeries(JByte(90), True)
xYDataItem0 = xYSeries1.addOrUpdate_orig(JByte(48), 53)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Null 'x' argument.
xYSeries0.addOrUpdate(JObject(None, JClass("java.lang.Number")), JObject(bigInteger0, JClass("java.lang.Number")))

# Test 6
# --- translated method: test6 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.ONE
integer0 = Integer(2259)
xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(bigInteger0, JClass("java.lang.Number")))

# Test 3
# --- translated method: test3_dup1 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object0)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-1.0), (-1.0))

# Test 19725
# --- translated method: test19725 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
boolean0 = simpleTimePeriod0.equals(xYSeries1)
xYSeries0.add(JDouble(2), JObject(integer0, JClass("java.lang.Number")), False)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries1.fireSeriesChanged()
boolean1 = xYSeries1.getAutoSort()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JDouble(2), 702.74232209279)

# Test 19565
# --- translated method: test19565 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
integer1 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(27.4, JObject(integer1, JClass("java.lang.Number")))
xYSeries0.add(1553.82260465, 1553.82260465, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer1, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(JObject(None, JClass("java.lang.Object")))
xYDataItem0 = xYSeries0.addOrUpdate((-109.3366851), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, 27.4)

# Test 19433
# --- translated method: test19433 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
double0 = JObject(xYSeries0.getX(2), JClass("java.lang.Double"))
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
boolean0 = simpleTimePeriod0.equals(xYSeries1)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)
xYDataItem1 = xYSeries0.addOrUpdate_orig(integer0, integer0)
xYSeries2 = XYSeries(double0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JObject(double0, JClass("java.lang.Number")), JObject(double0, JClass("java.lang.Number")))

# Test 19391
# --- translated method: test19391 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
xYDataItem0 = xYSeries1.remove(2)
boolean0 = simpleTimePeriod0.equals(xYSeries1)
xYDataItem1 = xYSeries0.addOrUpdate((-1.0), 0.0)
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")), False)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
boolean1 = xYSeries1.getAutoSort()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-1.0), (-1.0))

# Test 19123
# --- translated method: test19123 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
date0 = simpleTimePeriod0.getEnd()
date1 = simpleTimePeriod0.getStart()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object0)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-1.0), (-1.0))

# Test 1344
# --- translated method: test1344 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
boolean0 = simpleTimePeriod0.equals(number0)
int1 = xYSeries1.indexOf(integer0)
boolean1 = simpleTimePeriod0.equals(xYSeries1)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-1.0), (-1.0))

# Test 1168
# --- translated method: test1168 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
xYDataItem0 = xYSeries1.remove(2)
boolean0 = simpleTimePeriod0.equals(xYSeries1)
xYDataItem1 = xYSeries0.addOrUpdate((-1.0), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
boolean1 = xYSeries1.getAutoSort()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-1.0), (-1.0))

# Test 903
# --- translated method: test903 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
int1 = xYSeries1.indexOf(integer0)
boolean0 = simpleTimePeriod0.equals(xYSeries1)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-1.0), (-1.0))

# Test 1116
# --- translated method: test1116 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object0)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-1.0), (-1.0))

# Test 16815
# --- translated method: test16815 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.DEFAULT_LAYER
xYSeries0.add((-1.0), JObject(integer0, JClass("java.lang.Number")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-1.0), (-1437.0851174843))

# Test 18374
# --- translated method: test18374 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
int0 = xYSeries0.getItemCount()
xYSeries0.add(JDouble(1), JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(number0, JObject(integer0, JClass("java.lang.Number")))

# Test 18470
# --- translated method: test18470 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
integer0 = Integer(2)
xYSeries0 = XYSeries(simpleTimePeriod0)
xYSeries0.add(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JDouble(2), JDouble(2))

# Test 6
# --- translated method: test6_dup1 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.ONE
integer0 = Integer(2259)
xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(bigInteger0, JClass("java.lang.Number")))

# Test 8420
# --- translated method: test8420 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
boolean0 = simpleTimePeriod0.equals(xYSeries1)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYDataItem1 = xYSeries1.addOrUpdate(JDouble(2), JDouble(2))
integer1 = Integer(2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries1.addOrUpdate(number0, JObject(integer0, JClass("java.lang.Number")))

# Test 8400
# --- translated method: test8400 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(1)
object0 = xYSeries0.clone()
mockDate0 = Date()
oHLCDataItemArray0 = JArray(JClass("org.jfree.data.xy.OHLCDataItem"))(2)
oHLCDataItem0 = OHLCDataItem(mockDate0, (-1284.3893885), 4172.66507, 1, 4172.66507, 2)
oHLCDataItemArray0[0] = oHLCDataItem0
oHLCDataItem1 = OHLCDataItem(mockDate0, 4172.66507, (-1284.3893885), 1.0, (-1.0), (-1284.3893885))
oHLCDataItemArray0[1] = oHLCDataItem1
defaultOHLCDataset0 = DefaultOHLCDataset(simpleTimePeriod0, oHLCDataItemArray0)
date0 = defaultOHLCDataset0.getXDate(1, 1)
simpleTimePeriod1 = SimpleTimePeriod(mockDate0, date0)
object1 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(simpleTimePeriod1)
xYDataItem0 = xYSeries0.addOrUpdate(4520.127569836, JDouble(1))
xYSeries0.add(0.0, 0.0, True)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries1 = XYSeries(oHLCDataItem0, False)
xYSeries1.fireSeriesChanged()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, 1568.786881684)

# Test 8386
# --- translated method: test8386 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-2106.983065051831), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(0.07734350058623132, 0.0, True)
int0 = xYSeries0.getItemCount()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-2106.983065051831), (-570.0))

# Test 8367
# --- translated method: test8367 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object0)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
matrixSeries0 = MatrixSeries("", 2, 2)
number1 = matrixSeries0.getItem(2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(number1, number1)

# Test 8289
# --- translated method: test8289 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add((-2106.983065051831), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(0.0, 897.79985413077, True)
int0 = xYSeries0.getItemCount()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, (-2106.983065051831))

# Test 8199
# --- translated method: test8199 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
simpleTimePeriod1 = SimpleTimePeriod(JLong(0), JLong(0))
object1 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object1)
xYDataItem0 = xYSeries0.addOrUpdate((-942.017694), 1618.31673)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-942.017694), (-942.017694))

# Test 8104
# --- translated method: test8104 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
boolean0 = simpleTimePeriod0.equals(xYSeries1)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries1.addOrUpdate(0.0, 2458.66557)

# Test 8008
# --- translated method: test8008 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
date0 = simpleTimePeriod0.getStart()
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object0)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-1.0), (-1.0))

# Test 7934
# --- translated method: test7934 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.DEFAULT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object0)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)
integer1 = Integer(2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(number0, number0)

# Test 4088
# --- translated method: test4088 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
date0 = simpleTimePeriod0.getEnd()
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object0)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-1.0), (-1.0))

# Test 3388
# --- translated method: test3388 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
simpleTimePeriod1 = SimpleTimePeriod(2, 2)
boolean0 = simpleTimePeriod1.equals(number0)
xYDataItem0 = xYSeries0.addOrUpdate(JDouble(2), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JDouble(2), 0.0)

# Test 2196
# --- translated method: test2196 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object0)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-1.0), (-1.0))

# Test 1456
# --- translated method: test1456 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object0)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)
integer1 = Integer(2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(number0, number0)

# Test 672
# --- translated method: test672 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.TEN
integer0 = JLayeredPane.MODAL_LAYER
xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(bigInteger0, JClass("java.lang.Number")))

# Test 3890
# --- translated method: test3890 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.TEN
integer0 = JLayeredPane.PALETTE_LAYER
xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(bigInteger0, JClass("java.lang.Number")))

# Test 576
# --- translated method: test576 ---
serialDate0 = SerialDate.createInstance(305)
day0 = Day(serialDate0)
hour0 = Hour((-900), day0)
xYSeries0 = XYSeries(hour0, True, False)
xYSeries1 = xYSeries0.createCopy(0, 2)
double0 = Double(261.5603487312)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
# Null 'x' argument.
xYSeries0.addOrUpdate(JObject(None, JClass("java.lang.Number")), JObject(None, JClass("java.lang.Number")))

# Test 6
# --- translated method: test6_dup2 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.ONE
integer0 = Integer(2259)
xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(bigInteger0, JClass("java.lang.Number")))

# Test 11427
# --- translated method: test11427 ---
hour0 = Hour()
xYSeries0 = XYSeries(hour0)
xYSeries0.add(JObject(0, JClass("java.lang.Number")), JObject(23, JClass("java.lang.Number")))
int0 = xYSeries0.getItemCount()
xYSeries0.add((-2.147483648E9), JObject(23, JClass("java.lang.Number")))
number0 = xYSeries0.getX(0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, (-2.147483648E9))

# Test 11412
# --- translated method: test11412 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.DRAG_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
boolean0 = xYSeries0.isEmpty()
number0 = xYSeries0.getX(2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, JDouble(2))

# Test 11355
# --- translated method: test11355 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
xYSeries1 = XYSeries(integer0, True, True)
xYSeries0.fireSeriesChanged()
xYDataItem0 = xYSeries0.addOrUpdate(1.5, 1.5)
categoryTableXYDataset0 = CategoryTableXYDataset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(1.5, (-1436.056171))

# Test 10956
# --- translated method: test10956 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, JDouble(2))

# Test 10756
# --- translated method: test10756 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
xYSeries0.fireSeriesChanged()
stack0 = Stack()
xYDataItem0 = xYSeries0.addOrUpdate(0.0, 2.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
categoryTableXYDataset1 = CategoryTableXYDataset()
basicLabelUI0 = BasicLabelUI()
xYSeries0.addPropertyChangeListener(basicLabelUI0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(Double.NaN, 1164.894738574783)

# Test 10068
# --- translated method: test10068 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
boolean0 = xYSeries0.equals(integer0)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, JDouble(2))

# Test 309
# --- translated method: test309 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
stack0 = Stack()
xYSeries1.data = JObject(stack0, JClass("java.util.List"))
boolean0 = simpleTimePeriod0.equals(xYSeries1)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-1.0), (-1.0))

# Test 2046
# --- translated method: test2046 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object0)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate((-1.0), (-1.0))

# Test 8152
# --- translated method: test8152 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.DRAG_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(0.0, JDouble(2))

# Test 11489
# --- translated method: test11489 ---
month0 = Month(6, 6)
xYSeries0 = XYSeries(month0)
xYSeries1 = xYSeries0.createCopy((-276), 0)
xYSeries0.clear()
linkedList0 = LinkedList()
integer0 = Integer(0)
xYSeries0.fireSeriesChanged()
stack0 = Stack()
xYDataItem0 = xYSeries0.addOrUpdate(JDouble(0), 2.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
categoryTableXYDataset1 = CategoryTableXYDataset()
basicLabelUI0 = BasicLabelUI()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))
