# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Chart_5\PassingTests.java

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

# Test 3489
# --- translated method: test3489 ---
week0 = Week()
mockGregorianCalendar0 = GregorianCalendar()
xYSeries0 = XYSeries(mockGregorianCalendar0)
integer0 = JLayeredPane.POPUP_LAYER
xYSeries0.add(JDouble(53), JObject(integer0, JClass("java.lang.Number")), False)
xYSeries0.add(JDouble(53), JObject(53, JClass("java.lang.Number")), False)
xYDataItem0 = xYSeries0.addOrUpdate(229.081, 0.0)

# Test 767
# --- translated method: test767 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)

# Test 11438
# --- translated method: test11438 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
xYDataItem0 = xYSeries1.addOrUpdate((-3935.3852510502616), 0.0)
xYSeries2 = xYSeries1.createCopy(1, 1)
bigInteger0 = BigInteger.ONE
xYDataItem1 = xYSeries1.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))
xYDataItem2 = xYSeries2.addOrUpdate(number0, JObject(integer0, JClass("java.lang.Number")))

# Test 10981
# --- translated method: test10981 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
object0 = Object()
boolean0 = simpleTimePeriod0.equals(object0)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
xYSeries0.setDescription("puO}e7")
number0 = xYSeries0.getX(2)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
boolean1 = simpleTimePeriod0.equals(xYSeries1)
xYSeries1.setKey(integer0)
xYDataItem0 = xYSeries1.addOrUpdate((-3935.3852510502616), 0.0)
xYSeries2 = xYSeries1.createCopy(1, 1)
boolean2 = xYSeries2.equals(number0)
bigInteger0 = BigInteger.ONE
xYDataItem1 = xYSeries1.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))

# Test 6893
# --- translated method: test6893 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
integer0 = JLayeredPane.PALETTE_LAYER
boolean0 = False
xYSeries0 = XYSeries(simpleTimePeriod0, False, False)
xYDataItem0 = xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))

# Test 5470
# --- translated method: test5470 ---
millisecond0 = Millisecond()
xYSeries0 = XYSeries(millisecond0, False, False)
int0 = xYSeries0.getItemCount()
xYSeries0.add(JDouble(999), JObject(0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(0)
object0 = xYSeries0.clone()
xYSeries0.clear()
xYSeries1 = xYSeries0.createCopy(910, (-451))
object1 = xYSeries0.clone()
xYDataItem0 = xYSeries1.addOrUpdate(JDouble(0), JDouble((-451)))
xYSeries0.fireSeriesChanged()
xYSeries2 = XYSeries(millisecond0, False)
xYDataItem1 = xYSeries2.addOrUpdate(JDouble((-451)), 0.0)

# Test 3390
# --- translated method: test3390 ---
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
xYSeries2 = xYSeries1.createCopy(1, 1)
bigInteger0 = BigInteger.ONE
xYDataItem0 = xYSeries1.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))

# Test 12851
# --- translated method: test12851 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
bigInteger0 = BigInteger.TEN
short0 = bigInteger0.shortValueExact()
date0 = simpleTimePeriod0.getEnd()
xYDataItem0 = xYSeries0.addOrUpdate(JDouble(JShort(10)), 0.0)

# Test 1364
# --- translated method: test1364 ---
fixedMillisecond0 = FixedMillisecond(JLong(0))
xYSeries0 = XYSeries(fixedMillisecond0, False, False)
xYSeries1 = xYSeries0.createCopy((-2445), 0)
xYDataItem0 = XYDataItem(JDouble(JLong(0)), 0.0)
xYSeries1.add(xYDataItem0, False)
doubleArray0 = xYSeries1.toArray()
xYDataItem1 = xYSeries0.addOrUpdate(0.0, 2941.1741011148074)

# Test 815
# --- translated method: test815 ---
fixedMillisecond0 = FixedMillisecond((JLong(-1103)))
xYSeries0 = XYSeries(fixedMillisecond0)
year0 = Year(0)
regularTimePeriod0 = year0.previous()
xYSeries1 = XYSeries(year0)
xYSeries1.clear()
xYSeries2 = XYSeries(year0, True, True)
xYDataItem0 = xYSeries1.addOrUpdate(2345.9627, 1.0)

# Test 18110
# --- translated method: test18110 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
date0 = simpleTimePeriod0.getEnd()
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYDataItem0 = xYSeries0.addOrUpdate(JDouble(2), 0.0)

# Test 16445
# --- translated method: test16445 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
date0 = simpleTimePeriod0.getEnd()
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYDataItem0 = xYSeries0.addOrUpdate(JDouble(2), 0.0)

# Test 13932
# --- translated method: test13932 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
date0 = simpleTimePeriod0.getStart()
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object0)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)

# Test 4131
# --- translated method: test4131 ---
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
xYSeries1.add(1.0, number0, True)
xYSeries0.add(JObject(integer0, JClass("java.lang.Number")), number0, True)
boolean0 = simpleTimePeriod0.equals(xYSeries1)
xYDataItem1 = xYSeries0.addOrUpdate((-1.0), 0.0)

# Test 3526
# --- translated method: test3526 ---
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
xYSeries0.setNotify(False)
int1 = xYSeries1.indexOf(integer0)
xYDataItem0 = xYSeries0.addOrUpdate(852.91794, JDouble((-1)))

# Test 16480
# --- translated method: test16480 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
double0 = (-705.2493979730845)
xYSeries0 = XYSeries(simpleTimePeriod0, False, False)
xYSeries0.add((-705.2493979730845), 0.0, False)
int0 = xYSeries0.getItemCount()
double1 = 3383.9384767
integer0 = JLayeredPane.DEFAULT_LAYER
xYSeries0.add(3383.9384767, JObject(integer0, JClass("java.lang.Number")))
boolean0 = simpleTimePeriod0.equals(integer0)
xYDataItem0 = xYSeries0.addOrUpdate(3383.9384767, (-705.2493979730845))

# Test 9857
# --- translated method: test9857 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
double0 = JObject(xYSeries0.getX(2), JClass("java.lang.Double"))
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
xYDataItem0 = xYSeries0.getDataItem(2)
xYSeries1.add(1.0, JObject(double0, JClass("java.lang.Number")), False)
xYSeries2 = XYSeries(double0, False, False)
xYSeries2.add(JObject(double0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")), False)
object0 = Object()
boolean0 = simpleTimePeriod0.equals(object0)
xYSeries3 = XYSeries(xYDataItem0)
xYDataItem1 = xYSeries3.addOrUpdate((-1.0), Double.NaN)

# Test 5470
# --- translated method: test5470_dup1 ---
year0 = Year()
xYSeries0 = XYSeries(year0, True)
xYDataItem0 = xYSeries0.addOrUpdate(JObject((-9999), JClass("java.lang.Number")), JObject((-9999), JClass("java.lang.Number")))
xYDataItem1 = xYSeries0.addOrUpdate(JDouble(9999), JDouble(9999))

# Test 2222
# --- translated method: test2222 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
date0 = simpleTimePeriod0.getStart()
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
object0 = xYSeries0.clone()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
boolean0 = simpleTimePeriod0.equals(xYSeries1)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)

# Test 1798
# --- translated method: test1798 ---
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
list0 = xYSeries1.getItems()
xYDataItem1 = xYSeries1.addOrUpdate(JDouble((-1)), 2.0)

# Test 7975
# --- translated method: test7975 ---
quarter0 = Quarter()
xYSeries0 = XYSeries(quarter0, True, False)
xYDataItem0 = xYSeries0.addOrUpdate((-3448.822889949107), JDouble(1))
defaultTableXYDataset0 = DefaultTableXYDataset(False)
object0 = defaultTableXYDataset0.clone()
list0 = xYSeries0.getItems()
defaultTableXYDataset0.setIntervalPositionFactor(1)
xYSeries0.removeChangeListener(defaultTableXYDataset0)
xYDataItem1 = xYSeries0.addOrUpdate_orig(1, 4)
xYDataItem2 = xYSeries0.addOrUpdate_orig(1, 4)
xYDataItem3 = xYSeries0.addOrUpdate((-3448.822889949107), (-1038.20823696))

# Test 7635
# --- translated method: test7635 ---
quarter0 = Quarter()
xYSeries0 = XYSeries(quarter0, True, False)
xYSeries0.add(JDouble(1), JObject(1, JClass("java.lang.Number")))
double0 = 2259.4656180877
xYSeries0.add((-2341.0), 2259.4656180877, True)
int0 = xYSeries0.getItemCount()
xYSeries0.setNotify(False)
xYSeries0.add(0.0, JObject(4, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
mockDate0 = Date()
simpleTimePeriod0 = SimpleTimePeriod(mockDate0, mockDate0)
object1 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object1)
xYDataItem0 = xYSeries0.addOrUpdate((-2341.0), JDouble(2))
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
xYDataItem1 = xYSeries0.addOrUpdate(2259.4656180877, 0.0)

# Test 5155
# --- translated method: test5155 ---
quarter0 = Quarter()
xYSeries0 = XYSeries(quarter0, True, False)
xYDataItem0 = xYSeries0.addOrUpdate((-3448.822889949107), JDouble(1))
synthSplitPaneUI0 = SynthSplitPaneUI()
xYSeries0.addPropertyChangeListener(synthSplitPaneUI0)
defaultTableXYDataset0 = DefaultTableXYDataset(False)
object0 = defaultTableXYDataset0.clone()
list0 = xYSeries0.getItems()
defaultTableXYDataset0.setIntervalPositionFactor(1)
xYSeries0.removeChangeListener(defaultTableXYDataset0)
xYDataItem1 = xYSeries0.addOrUpdate_orig(4, 4)
xYDataItem2 = xYSeries0.addOrUpdate_orig(1, 4)
xYDataItem3 = xYSeries0.addOrUpdate_orig(1, 4)
boolean0 = xYSeries0.getAllowDuplicateXValues()
doubleArray0 = xYSeries0.toArray()
xYDataItem4 = xYSeries0.addOrUpdate(JDouble(4), (-2064.769744378368))

# Test 4864
# --- translated method: test4864 ---
quarter0 = Quarter()
xYSeries0 = XYSeries(quarter0, True, False)
xYSeries0.add(JDouble(1), JObject(1, JClass("java.lang.Number")))
xYSeries0.add((-2341.0), 2259.4656180877, True)
int0 = xYSeries0.getItemCount()
xYSeries0.setNotify(False)
xYSeries0.add(0.0, JObject(4, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
mockDate0 = Date()
simpleTimePeriod0 = SimpleTimePeriod(mockDate0, mockDate0)
object1 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object1)
xYDataItem0 = xYSeries0.addOrUpdate((-2341.0), JDouble(2))
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
xYDataItem1 = xYSeries0.addOrUpdate(2259.4656180877, 0.0)

# Test 4012
# --- translated method: test4012 ---
quarter0 = Quarter()
xYSeries0 = XYSeries(quarter0, True, False)
xYDataItem0 = xYSeries0.addOrUpdate((-3448.822889949107), JDouble(1))
defaultTableXYDataset0 = DefaultTableXYDataset(False)
object0 = defaultTableXYDataset0.clone()
list0 = xYSeries0.getItems()
defaultTableXYDataset0.setIntervalPositionFactor(1)
xYSeries0.removeChangeListener(defaultTableXYDataset0)
xYDataItem1 = xYSeries0.addOrUpdate_orig(1, 4)
xYDataItem2 = xYSeries0.addOrUpdate_orig(1, 4)
boolean0 = xYSeries0.getAllowDuplicateXValues()
doubleArray0 = xYSeries0.toArray()
xYDataItem3 = xYSeries0.addOrUpdate(JDouble(4), (-2064.769744378368))
int0 = 5
integer0 = Integer(5)
xYDataItem4 = xYSeries0.addOrUpdate(JObject(4, JClass("java.lang.Number")), JObject(4, JClass("java.lang.Number")))

# Test 3679
# --- translated method: test3679 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
date0 = simpleTimePeriod0.getEnd()
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object0)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)

# Test 1269
# --- translated method: test1269 ---
quarter0 = Quarter()
xYSeries0 = XYSeries(quarter0, True, False)
defaultTableXYDataset0 = DefaultTableXYDataset(False)
list0 = xYSeries0.getItems()
defaultTableXYDataset0.setIntervalPositionFactor(1)
xYSeries0.removeChangeListener(defaultTableXYDataset0)
xYDataItem0 = xYSeries0.addOrUpdate_orig(1, 4)
boolean0 = xYSeries0.getAllowDuplicateXValues()
xYDataItem1 = xYSeries0.addOrUpdate_orig(1, 4)
boolean1 = xYSeries0.getAllowDuplicateXValues()
doubleArray0 = xYSeries0.toArray()
xYDataItem2 = xYSeries0.addOrUpdate(JDouble(4), (-2065.0396))

# Test 525
# --- translated method: test525 ---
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

# Test 68
# --- translated method: test68 ---
serialDate0 = SerialDate.createInstance(305)
day0 = Day(serialDate0)
hour0 = Hour((-900), day0)
xYSeries0 = XYSeries(hour0, True, False)
xYDataItem0 = xYSeries0.addOrUpdate(1.0, JDouble((-1)))

# Test 11546
# --- translated method: test11546 ---
month0 = Month(6, 6)
xYSeries0 = XYSeries(month0)
xYSeries1 = xYSeries0.createCopy((-276), 0)
xYSeries0.clear()
linkedList0 = LinkedList()
integer0 = Integer(0)
xYSeries0.fireSeriesChanged()
stack0 = Stack()
xYDataItem0 = xYSeries0.addOrUpdate(0.0, 2.0)
categoryTableXYDataset0 = CategoryTableXYDataset()
categoryTableXYDataset1 = CategoryTableXYDataset()
basicLabelUI0 = BasicLabelUI()
xYSeries0.addPropertyChangeListener(basicLabelUI0)
xYDataItem1 = xYSeries1.addOrUpdate(JDouble(6), 0.0)

# Test 11490
# --- translated method: test11490 ---
hour0 = Hour()
xYSeries0 = XYSeries(hour0)
xYDataItem0 = xYSeries0.addOrUpdate(JDouble(0), JDouble(23))
synthLabelUI0 = SynthLabelUI()
xYSeries0.addPropertyChangeListener(synthLabelUI0)
xYDataItem1 = xYSeries0.addOrUpdate(274.36855, 0.0)
xYDataItem2 = xYSeries0.addOrUpdate(JObject(23, JClass("java.lang.Number")), JObject(23, JClass("java.lang.Number")))

# Test 11462
# --- translated method: test11462 ---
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
jButton0 = JButton("org.jfree.data.xy.XYSeries")
boolean0 = basicLabelUI0.contains(jButton0, 1278, 2949)
xYSeries0.addPropertyChangeListener(basicLabelUI0)
xYDataItem1 = xYSeries1.addOrUpdate(JDouble(6), 0.0)
xYDataItem2 = xYSeries1.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))

# Test 919
# --- translated method: test919 ---
month0 = Month()
regularTimePeriod0 = month0.previous()
calendar0 = GregorianCalendar.getInstance()
month0.peg(calendar0)
xYSeries0 = XYSeries(regularTimePeriod0, False, False)
xYSeries0.setDescription("0P1pkXnV")
regularTimePeriod1 = month0.next()
float0 = Float(4236.1725907059)
xYDataItem0 = xYSeries0.addOrUpdate(Double.NaN, 4236.1725907059)

# Test 2696
# --- translated method: test2696 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
mockDate0 = Date(JLong(0))
day0 = Day(mockDate0)
year0 = Year(4)
week0 = Week(29, year0)
xYSeries0 = XYSeries(week0, False)
bigInteger0 = BigInteger.ONE
xYSeries0.setMaximumItemCount(53)
xYDataItem0 = xYSeries0.addOrUpdate(JObject((-9999), JClass("java.lang.Number")), JObject(53, JClass("java.lang.Number")))
xYDataItem1 = xYSeries0.addOrUpdate(JObject((-9999), JClass("java.lang.Number")), JObject((-9999), JClass("java.lang.Number")))

# Test 3812
# --- translated method: test3812 ---
second0 = Second()
date0 = second0.getStart()
timeSeriesDataItem0 = TimeSeriesDataItem(JObject(second0, JClass("org.jfree.data.time.RegularTimePeriod")), JObject(59, JClass("java.lang.Number")))
regularTimePeriod0 = second0.next()
xYSeries0 = XYSeries(timeSeriesDataItem0, True)
xYDataItem0 = xYSeries0.addOrUpdate(5199.56, JDouble((-1811)))

# Test 3189
# --- translated method: test3189 ---
mockDate0 = Date(2886, 2886, 2886, (-1750), 364)
week0 = Week(mockDate0)
xYSeries0 = XYSeries(mockDate0, True, False)
xYSeries0.add(JObject(53, JClass("java.lang.Number")), JObject(53, JClass("java.lang.Number")), True)
oHLCDataItem0 = OHLCDataItem(mockDate0, 368.31596688, (-1.0), (-1750), (-290.94960222), (-290.94960222))
xYDataItem0 = xYSeries0.addOrUpdate(JObject(53, JClass("java.lang.Number")), JObject(1, JClass("java.lang.Number")))
xYDataItem1 = xYSeries0.addOrUpdate(JObject(53, JClass("java.lang.Number")), JObject(1, JClass("java.lang.Number")))

# Test 2947
# --- translated method: test2947 ---
second0 = Second()
date0 = second0.getStart()
timeSeriesDataItem0 = TimeSeriesDataItem(JObject(second0, JClass("org.jfree.data.time.RegularTimePeriod")), JObject(59, JClass("java.lang.Number")))
minute0 = second0.getMinute()
simpleTimeZone0 = SimpleTimeZone(0, "")
locale0 = Locale.forLanguageTag("")
calendar0 = GregorianCalendar.getInstance(JObject(simpleTimeZone0, JClass("java.util.TimeZone")), locale0)
long0 = second0.getLastMillisecond(calendar0)
xYSeries0 = XYSeries(timeSeriesDataItem0, True)
xYDataItem0 = xYSeries0.addOrUpdate(5199.56, JDouble((-1811)))

# Test 1233
# --- translated method: test1233 ---
year0 = Year()
month0 = Month(2, year0)
regularTimePeriod0 = month0.next()
date0 = regularTimePeriod0.getStart()
long0 = regularTimePeriod0.getLastMillisecond()
xYSeries0 = XYSeries(regularTimePeriod0, False, False)
date1 = month0.getEnd()
long1 = Long(JLong(0))
xYSeries0.add(JObject((-9999), JClass("java.lang.Number")), JObject(long1, JClass("java.lang.Number")), False)
oHLCDataItemArray0 = JArray(JClass("org.jfree.data.xy.OHLCDataItem"))(6)
oHLCDataItem0 = OHLCDataItem(date0, (-9999), 9999, (-2522.282549973618), 9999, (-9999))
oHLCDataItemArray0[0] = oHLCDataItem0
xYDataItem0 = xYSeries0.addOrUpdate(JObject((-9999), JClass("java.lang.Number")), JObject((-9999), JClass("java.lang.Number")))

# Test 98
# --- translated method: test98 ---
mockDate0 = Date((-1887), (-1887), (-1887), (-1750), 364)
week0 = Week(mockDate0)
xYSeries0 = XYSeries(week0)
xYSeries1 = xYSeries0.createCopy((-1750), 364)
xYDataItem0 = xYSeries1.addOrUpdate(JObject(1, JClass("java.lang.Number")), JObject(53, JClass("java.lang.Number")))

# Test 15937
# --- translated method: test15937 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
xYDataItem0 = xYSeries0.addOrUpdate(1.0, (-2117.042))

# Test 15449
# --- translated method: test15449 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
xYDataItem0 = xYSeries0.addOrUpdate(1.0, 0.0)

# Test 14612
# --- translated method: test14612 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
xYDataItem0 = xYSeries0.addOrUpdate(1.0, 0.0)

# Test 9067
# --- translated method: test9067 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
double0 = 0.0
xYDataItem0 = xYSeries0.addOrUpdate(1.0, 0.0)

# Test 12868
# --- translated method: test12868 ---
year0 = Year()
xYSeries0 = XYSeries(year0, False, False)
xYSeries0.add(JDouble((-9999)), JDouble(9999), False)
int0 = xYSeries0.hashCode()
xYDataItem0 = XYDataItem(JObject(9999, JClass("java.lang.Number")), JObject((-9999), JClass("java.lang.Number")))
string0 = xYDataItem0.toString()
timeZone0 = TimeZone.getDefault()
object0 = xYDataItem0.clone()
locale0 = Locale.forLanguageTag("[9999.0, -9999.0]")
mockGregorianCalendar0 = GregorianCalendar(timeZone0, locale0)
simpleTimeZone0 = SimpleTimeZone((-9999), "[9999.0, -9999.0]")
mockGregorianCalendar0.setTimeZone(simpleTimeZone0)
year0.peg(mockGregorianCalendar0)
xYSeries0.add(xYDataItem0, True)
synthRadioButtonMenuItemUI0 = SynthRadioButtonMenuItemUI()
dateFormatSymbols0 = DateFormatSymbols.getInstance()
xYDataItem1 = xYSeries0.addOrUpdate_orig((-9999), (-9999))
xYDataItem2 = xYSeries0.addOrUpdate(JObject((-9999), JClass("java.lang.Number")), JObject(9999, JClass("java.lang.Number")))

# Test 4314
# --- translated method: test4314 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
double0 = 1.0
xYDataItem0 = xYSeries0.addOrUpdate(1.0, 1.0)

# Test 2074
# --- translated method: test2074 ---
mockDate0 = Date(1988, 152, 0, 453, 152)
timeZone0 = TimeZone.getTimeZone("eSx@:;x]k2rr")
mockDate0.setTime(1988)
second0 = Second(mockDate0, timeZone0)
timeZone0.setRawOffset(1988)
millisecond0 = Millisecond(152, second0)
second1 = millisecond0.getSecond()
long0 = second0.getMiddleMillisecond()
xYSeries0 = XYSeries(millisecond0, True, True)
xYDataItem0 = xYSeries0.addOrUpdate(JObject(999, JClass("java.lang.Number")), JObject(999, JClass("java.lang.Number")))

# Test 1140
# --- translated method: test1140 ---
year0 = Year()
xYSeries0 = XYSeries(year0, False, False)
xYSeries0.add(JDouble((-9999)), JDouble(9999), False)
int0 = xYSeries0.hashCode()
xYDataItem0 = XYDataItem(JObject(9999, JClass("java.lang.Number")), JObject((-9999), JClass("java.lang.Number")))
string0 = xYDataItem0.toString()
timeZone0 = TimeZone.getDefault()
locale0 = Locale.forLanguageTag("[9999.0, -9999.0]")
xYDataItem1 = xYSeries0.addOrUpdate(JDouble((-9999)), (-1925.5848173329184))

# Test 316
# --- translated method: test316 ---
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

# Test 38
# --- translated method: test38 ---
quarter0 = Quarter()
xYSeries0 = XYSeries(quarter0, False, False)
xYDataItem0 = xYSeries0.addOrUpdate(JDouble(1), JDouble(4))

# Test 11298
# --- translated method: test11298 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
mockDate0 = Date(JLong(0))
second0 = Second(mockDate0)
minute0 = Minute()
second1 = Second((-1594), minute0)
regularTimePeriod0 = second1.next()
xYSeries1 = XYSeries(integer0)
date0 = second0.getStart()
xYSeries2 = xYSeries0.createCopy(5, 13)
xYSeries1.add((-2133.86402), JDouble(5), False)
xYDataItem0 = xYSeries1.addOrUpdate(JObject(59, JClass("java.lang.Number")), JObject(0, JClass("java.lang.Number")))
xYDataItem1 = xYSeries0.addOrUpdate(JDouble(0), (-2041.72840446))

# Test 8744
# --- translated method: test8744 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
xYSeries0.setMaximumItemCount(6)
xYSeries0.add((-1303.0), 1336.113415183913, True)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)

# Test 3517
# --- translated method: test3517 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
xYDataItem0 = xYSeries0.addOrUpdate(JDouble(2), 2072.38212048)

# Test 2996
# --- translated method: test2996 ---
defaultTableXYDataset0 = DefaultTableXYDataset(False)
mockDate0 = Date(JLong(2197))
second0 = Second(mockDate0)
regularTimePeriod0 = second0.next()
xYSeries0 = XYSeries(regularTimePeriod0)
xYSeries1 = xYSeries0.createCopy(820, 2020)
xYSeries0.add((-4326.34012685), JDouble(59), False)
xYDataItem0 = xYSeries0.addOrUpdate(JObject(59, JClass("java.lang.Number")), JObject(59, JClass("java.lang.Number")))
xYDataItem1 = xYSeries0.addOrUpdate(1530.8966666, JDouble((-44)))

# Test 1397
# --- translated method: test1397 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.ZERO
bigInteger1 = bigInteger0.pow(2265)
xYDataItem0 = xYSeries0.addOrUpdate_orig(bigInteger0, bigInteger0)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
xYDataItem1 = xYSeries0.addOrUpdate((-1487.0809106258448), 555.0705617535)

# Test 141
# --- translated method: test141 ---
long0 = JLong(219)
mockDate0 = Date(JLong(219))
month0 = Month(mockDate0)
xYSeries0 = XYSeries(month0)
integer0 = Integer((-1252))
xYDataItem0 = xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))
xYDataItem1 = xYSeries0.addOrUpdate((-13.132538095998607), 1037.0906932639662)

# Test 19
# --- translated method: test19 ---
long0 = JLong(219)
mockDate0 = Date(JLong(219))
month0 = Month(mockDate0)
xYSeries0 = XYSeries(month0)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 1037.0906932639662)

# Test 17564
# --- translated method: test17564 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
date0 = simpleTimePeriod0.getStart()
simpleTimePeriod1 = SimpleTimePeriod(JLong(1824), JLong(1824))
object0 = xYSeries0.clone()
xYDataItem0 = xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))
xYDataItem1 = XYDataItem(JDouble(JLong(1824)), 2532.87494)
boolean0 = simpleTimePeriod0.equals(xYDataItem1)
xYDataItem2 = xYSeries0.addOrUpdate(Double.NEGATIVE_INFINITY, JDouble(JLong(1824)))

# Test 17435
# --- translated method: test17435 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
date0 = simpleTimePeriod0.getStart()
xYSeries0.add(2532.87494, (-1746.2397), False)
int0 = xYSeries0.getItemCount()
xYSeries0.add(1.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(1)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
bigInteger0 = BigInteger.ZERO
xYSeries0.updateByIndex(1, number0)
xYDataItem0 = xYSeries1.addOrUpdate(169.406548038, 2916.130634157361)

# Test 17312
# --- translated method: test17312 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
date0 = simpleTimePeriod0.getStart()
double0 = (-1746.2397)
int0 = xYSeries0.getItemCount()
xYSeries0.add(1.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(0)
object0 = xYSeries0.clone()
bigInteger0 = BigInteger.ZERO
xYSeries0.updateByIndex(0, number0)
xYDataItem0 = xYSeries0.addOrUpdate(169.406548038, 2916.130634157361)

# Test 15664
# --- translated method: test15664 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
date0 = simpleTimePeriod0.getStart()
xYSeries0.add(2532.87494, (-1746.2397), False)
int0 = xYSeries0.getItemCount()
xYSeries0.add(1.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(1)
object0 = Object()
boolean0 = simpleTimePeriod0.equals(object0)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
xYDataItem0 = xYSeries1.addOrUpdate(Double.POSITIVE_INFINITY, 2292.43476434565)

# Test 15401
# --- translated method: test15401 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
double0 = 2532.87494
date0 = simpleTimePeriod0.getStart()
xYSeries0.add(2532.87494, (-1746.2397), False)
int0 = xYSeries0.getItemCount()
xYSeries0.add(1.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(1)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
bigInteger0 = BigInteger.ZERO
xYSeries0.updateByIndex(1, number0)
xYDataItem0 = xYSeries1.addOrUpdate(169.406548038, 2916.130634157361)

# Test 7828
# --- translated method: test7828 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
simpleTimePeriod1 = SimpleTimePeriod(JLong(0), JLong(1824))
object0 = xYSeries0.clone()
xYDataItem0 = xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))
boolean0 = simpleTimePeriod1.equals(JObject(None, JClass("java.lang.Object")))
xYDataItem1 = xYSeries0.addOrUpdate(JDouble(2), JDouble(JLong(1824)))

# Test 7661
# --- translated method: test7661 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
date0 = simpleTimePeriod0.getStart()
int0 = xYSeries0.getItemCount()
xYSeries0.add(1.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(0)
object0 = xYSeries0.clone()
bigInteger0 = BigInteger.ZERO
xYSeries0.updateByIndex(0, number0)
xYDataItem0 = xYSeries0.addOrUpdate(169.406548038, 2916.130634157361)

# Test 7402
# --- translated method: test7402 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
simpleTimePeriod1 = SimpleTimePeriod(JLong(0), JLong(1824))
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
xYDataItem0 = xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))
boolean0 = simpleTimePeriod1.equals(JObject(None, JClass("java.lang.Object")))
xYDataItem1 = xYSeries0.addOrUpdate(JDouble(2), JDouble(JLong(1824)))
xYDataItem2 = xYSeries1.addOrUpdate((-2333.0), Double.NEGATIVE_INFINITY)

# Test 6061
# --- translated method: test6061 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
date0 = simpleTimePeriod0.getStart()
xYSeries0.add(2532.87494, (-1746.2397), False)
int0 = xYSeries0.getItemCount()
xYSeries0.add(1.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(1)
object0 = xYSeries0.clone()
bigInteger0 = BigInteger.ZERO
xYSeries0.updateByIndex(1, number0)
xYSeries1 = xYSeries0.createCopy(1, 1)
xYDataItem0 = xYSeries1.addOrUpdate(169.406548038, 2916.130634157361)

# Test 6041
# --- translated method: test6041 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
long0 = JLong(1824)
simpleTimePeriod1 = SimpleTimePeriod(JLong(0), JLong(1824))
object0 = xYSeries0.clone()
xYDataItem0 = xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))
boolean0 = simpleTimePeriod1.equals(JObject(None, JClass("java.lang.Object")))
xYDataItem1 = xYSeries0.addOrUpdate(JDouble(2), JDouble(JLong(1824)))

# Test 5484
# --- translated method: test5484 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
date0 = simpleTimePeriod0.getStart()
xYSeries0.add(2532.87494, JObject(integer0, JClass("java.lang.Number")))
bigInteger0 = BigInteger.ONE
integer1 = Integer((-1687))
xYDataItem0 = xYSeries0.addOrUpdate(JDouble((-1687)), JDouble((-1687)))

# Test 4417
# --- translated method: test4417 ---
mockDate0 = Date()
xYSeries0 = XYSeries("Null 'description' argument.", False, False)
simpleTimePeriod0 = SimpleTimePeriod(JLong(371), JLong(2363))
date0 = simpleTimePeriod0.getStart()
boolean0 = simpleTimePeriod0.equals(xYSeries0)
xYDataItem0 = xYSeries0.addOrUpdate(JDouble(JLong(12)), 0.0)
xYDataItem1 = xYSeries0.addOrUpdate(JDouble(JLong(12)), 0.0)
xYSeries0.add(0.0, JDouble(JLong(12)), False)
short0 = Short(JShort(1600))
xYDataItem2 = xYSeries0.addOrUpdate_orig(short0, short0)
xYSeries0.fireSeriesChanged()
xYSeries1 = XYSeries(short0, True, True)
xYDataItem3 = xYSeries1.addOrUpdate(JObject(short0, JClass("java.lang.Number")), JObject(short0, JClass("java.lang.Number")))

# Test 3157
# --- translated method: test3157 ---
mockDate0 = Date()
xYSeries0 = XYSeries("Null 'description' argument.", False, False)
simpleTimePeriod0 = SimpleTimePeriod((-1159), JLong(12))
date0 = simpleTimePeriod0.getStart()
boolean0 = simpleTimePeriod0.equals(mockDate0)
xYDataItem0 = xYSeries0.addOrUpdate(JDouble((-1159)), (-1429.53149850282))
xYSeries0.add(0.0, JDouble((-1159)), False)
short0 = Short(JShort((-468)))
xYDataItem1 = xYSeries0.addOrUpdate_orig(short0, short0)
xYDataItem2 = xYSeries0.addOrUpdate(JObject(short0, JClass("java.lang.Number")), JObject(short0, JClass("java.lang.Number")))

# Test 2458
# --- translated method: test2458 ---
simpleHistogramBin0 = SimpleHistogramBin(2.0, Double.POSITIVE_INFINITY, False, True)
simpleHistogramBin0.setItemCount(25)
fixedMillisecond0 = FixedMillisecond(JLong(24))
xYSeries0 = XYSeries(fixedMillisecond0, False, False)
xYSeries0.add(JDouble((JLong(-1949))), 1663.43984269, False)
int0 = xYSeries0.getItemCount()
long0 = Long(JLong(2))
xYSeries0.add(JDouble(25), JObject(long0, JClass("java.lang.Number")))
object0 = xYSeries0.clone()
mockDate0 = Date(25, (-1), 1)
instant0 = mockDate0.toInstant()
date0 = Date.from_(instant0)
simpleTimePeriod0 = SimpleTimePeriod(date0, date0)
object1 = xYSeries0.clone()
boolean0 = simpleTimePeriod0.equals(object1)
xYDataItem0 = xYSeries0.addOrUpdate(JDouble((JLong(-1949))), (-1439.23))

# Test 1859
# --- translated method: test1859 ---
xYDataItem0 = XYDataItem((-2.147483648E9), 232.45237878661)
xYSeries0 = XYSeries(xYDataItem0, True)
xYSeries1 = xYSeries0.createCopy(Integer.MAX_VALUE, Integer.MAX_VALUE)
defaultXYDataset0 = DefaultXYDataset()
xYSeries0.removeChangeListener(defaultXYDataset0)
xYSeries1.fireSeriesChanged()
xYDataItem1 = xYSeries0.addOrUpdate((-2.147483648E9), 232.45237878661)

# Test 16868
# --- translated method: test16868 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
xYDataItem0 = xYSeries1.addOrUpdate(JDouble(2), 0.0)
boolean0 = simpleTimePeriod0.equals(JObject(None, JClass("java.lang.Object")))
xYDataItem1 = xYSeries1.addOrUpdate((-2141.22079214), (-1.7976931348623157E308))

# Test 16840
# --- translated method: test16840 ---
minute0 = Minute()
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0 = XYSeries(integer0, True)
xYSeries0.add(JObject(59, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(0.0, JObject(59, JClass("java.lang.Number")))
integer1 = JLayeredPane.FRAME_CONTENT_LAYER
xYDataItem0 = xYSeries0.addOrUpdate((-3120.51), (-1.7976931348623157E308))

# Test 16829
# --- translated method: test16829 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = xYSeries0.createCopy(2, 2)
xYDataItem0 = xYSeries0.remove(2)
boolean0 = simpleTimePeriod0.equals(xYDataItem0)
xYDataItem1 = xYSeries1.addOrUpdate((-2141.22079214), (-1.7976931348623157E308))

# Test 14802
# --- translated method: test14802 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = xYSeries0.createCopy(2, 2)
xYDataItem0 = xYSeries0.remove(2)
boolean0 = simpleTimePeriod0.equals(xYDataItem0)
double0 = (-1.7976931348623157E308)
xYDataItem1 = xYSeries1.addOrUpdate((-2141.22079214), (-1.7976931348623157E308))

# Test 14758
# --- translated method: test14758 ---
minute0 = Minute()
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0 = XYSeries(integer0, True)
xYSeries0.add(JObject(59, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(0.0, JObject(59, JClass("java.lang.Number")))
integer1 = JLayeredPane.FRAME_CONTENT_LAYER
xYDataItem0 = xYSeries0.addOrUpdate((-3120.51), (-1.7976931348623157E308))

# Test 12979
# --- translated method: test12979 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYDataItem0 = xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
boolean0 = simpleTimePeriod0.equals(xYSeries1)
xYDataItem1 = xYSeries0.addOrUpdate((-1.0), 0.0)

# Test 4928
# --- translated method: test4928 ---
minute0 = Minute()
mockDate0 = Date()
timeZone0 = TimeZone.getTimeZone("TimeSeries.update(TimePeriod, Number):  period does not exist.")
minute1 = Minute(mockDate0, timeZone0)
xYSeries0 = XYSeries(minute1, False, False)
object0 = xYSeries0.clone()
mockDate1 = Date()
integer0 = Integer(59)
xYDataItem0 = xYSeries0.addOrUpdate_orig(0, 59)
xYSeries0.fireSeriesChanged()
xYDataItem1 = xYSeries0.addOrUpdate(JObject(0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))

# Test 4849
# --- translated method: test4849 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYDataItem0 = xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
xYSeries1 = XYSeries(integer0, False, False)
xYDataItem1 = xYSeries1.addOrUpdate(1.5, 1.5)
bigInteger0 = BigInteger.TEN
int0 = xYSeries0.indexOf(integer0)
float0 = Float(1.5)
xYDataItem2 = xYSeries1.addOrUpdate(JObject(float0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))
object0 = xYSeries0.clone()
object1 = xYSeries1.clone()
boolean0 = xYSeries1.equals(object1)
integer1 = JLayeredPane.FRAME_CONTENT_LAYER
xYDataItem3 = xYSeries0.addOrUpdate(JObject(bigInteger0, JClass("java.lang.Number")), JObject(bigInteger0, JClass("java.lang.Number")))

# Test 1229
# --- translated method: test1229 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.ONE
integer0 = Integer(2259)
xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer0)
xYDataItem1 = xYSeries0.addOrUpdate(JObject(bigInteger0, JClass("java.lang.Number")), JObject(bigInteger0, JClass("java.lang.Number")))

# Test 769
# --- translated method: test769 ---
hour0 = Hour()
xYSeries0 = XYSeries(hour0, False, False)
xYDataItem0 = xYSeries0.addOrUpdate(JObject(23, JClass("java.lang.Number")), JObject(23, JClass("java.lang.Number")))

# Test 136
# --- translated method: test136 ---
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

# Test 82
# --- translated method: test82 ---
second0 = Second()
date0 = second0.getStart()
xYSeries0 = XYSeries(second0)
xYDataItem0 = xYSeries0.addOrUpdate(JObject(0, JClass("java.lang.Number")), JObject(59, JClass("java.lang.Number")))

# Test 15842
# --- translated method: test15842 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True, True)
integer0 = JLayeredPane.DEFAULT_LAYER
double0 = 1.0
xYDataItem0 = xYSeries0.addOrUpdate(1.0, Double.POSITIVE_INFINITY)
xYDataItem1 = xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))

# Test 13413
# --- translated method: test13413 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
integer0 = JLayeredPane.PALETTE_LAYER
categoryTableXYDataset0 = CategoryTableXYDataset()
int0 = (-184)
mockDate0 = Date((-184), (-184), (-184), 527, 527)
xYSeries0 = XYSeries(integer0, True, True)
integer1 = JLayeredPane.DEFAULT_LAYER
xYDataItem0 = xYSeries0.addOrUpdate(1.0, (-1.0))
xYDataItem1 = xYSeries0.addOrUpdate(JObject(integer1, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))

# Test 12419
# --- translated method: test12419 ---
year0 = Year(32)
xYSeries0 = XYSeries(year0)
boolean0 = xYSeries0.getAutoSort()
xYSeries0.add(JDouble((-9999)), JDouble(32))
timeZone0 = TimeZone.getDefault()
xYSeries1 = XYSeries(year0, True, True)
integer0 = JLayeredPane.DEFAULT_LAYER
xYDataItem0 = xYSeries1.addOrUpdate((-1.0), 639.060853211526)
xYDataItem1 = xYSeries0.addOrUpdate(JObject(9999, JClass("java.lang.Number")), JObject(9999, JClass("java.lang.Number")))

# Test 9129
# --- translated method: test9129 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
integer0 = JLayeredPane.PALETTE_LAYER
categoryTableXYDataset0 = CategoryTableXYDataset()
int0 = (-184)
int1 = 527
mockDate0 = Date((-184), (-184), (-184), 527, 527)
xYSeries0 = XYSeries(integer0, True, True)
integer1 = JLayeredPane.DEFAULT_LAYER
xYDataItem0 = xYSeries0.addOrUpdate(1.0, (-1.0))
xYDataItem1 = xYSeries0.addOrUpdate(JObject(integer1, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))

# Test 9530
# --- translated method: test9530 ---
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0 = XYSeries(integer0, True, False)
xYSeries0.add(2.0, 2208.3936699972)
integer1 = JLayeredPane.DRAG_LAYER
xYDataItem0 = xYSeries0.addOrUpdate_orig(integer1, integer0)
integer2 = Integer(5)
short0 = Short(JShort(395))
short1 = Short(JShort(273))
xYDataItem1 = xYSeries0.addOrUpdate_orig(short0, short1)
integer3 = JLayeredPane.MODAL_LAYER
xYDataItem2 = xYSeries0.addOrUpdate(JObject(integer1, JClass("java.lang.Number")), JObject(integer3, JClass("java.lang.Number")))

# Test 8876
# --- translated method: test8876 ---
integer0 = JLayeredPane.PALETTE_LAYER
integer1 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0 = XYSeries(integer1, False, False)
xYSeries0.add(2107.01779, 2107.01779)
xYSeries1 = XYSeries(integer1, False, False)
xYSeries0.add(2.0, 2.0)
integer2 = JLayeredPane.DRAG_LAYER
xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer1)
integer3 = Integer(5)
xYDataItem1 = xYSeries0.addOrUpdate_orig(integer0, integer2)
xYDataItem2 = xYSeries0.addOrUpdate(JObject(integer2, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))

# Test 10925
# --- translated method: test10925 ---
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0 = XYSeries(integer0, False, False)
xYDataItem0 = xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))
xYDataItem1 = xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))

# Test 1977
# --- translated method: test1977 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
bigInteger0 = BigInteger.ONE
integer0 = Integer(0)
xYDataItem0 = xYSeries0.addOrUpdate(JDouble(0), Double.POSITIVE_INFINITY)

# Test 1824
# --- translated method: test1824 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
integer0 = JLayeredPane.PALETTE_LAYER
categoryTableXYDataset0 = CategoryTableXYDataset()
mockDate0 = Date((-184), (-184), (-184), 527, 527)
xYSeries0 = XYSeries(integer0, True, True)
integer1 = JLayeredPane.DEFAULT_LAYER
xYDataItem0 = xYSeries0.addOrUpdate(1.0, (-1.0))
xYDataItem1 = xYSeries0.addOrUpdate(JObject(integer1, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))

# Test 1751
# --- translated method: test1751 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.DRAG_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = xYSeries0.createCopy(2, 2)
xYSeries0.setKey(integer0)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)

# Test 997
# --- translated method: test997 ---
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

# Test 5968
# --- translated method: test5968 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(JDouble(2), JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)

# Test 2684
# --- translated method: test2684 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
date0 = simpleTimePeriod0.getStart()
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
boolean0 = simpleTimePeriod0.equals(xYSeries1)
xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0)

# Test 2510
# --- translated method: test2510 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
xYDataItem0 = xYSeries0.addOrUpdate(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")))
boolean0 = simpleTimePeriod0.equals(JObject(None, JClass("java.lang.Object")))
int0 = xYSeries0.getItemCount()
xYSeries0.add(0.0, JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
xYSeries1 = JObject(xYSeries0.clone(), JClass("org.jfree.data.xy.XYSeries"))
boolean1 = simpleTimePeriod0.equals(xYSeries1)
xYDataItem1 = xYSeries0.addOrUpdate((-1.0), 0.0)

# Test 9028
# --- translated method: test9028 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
categoryTableXYDataset0 = CategoryTableXYDataset()
xYSeries1 = XYSeries(integer0, False, False)
xYSeries1.add(JObject(integer0, JClass("java.lang.Number")), JObject(integer0, JClass("java.lang.Number")), False)
xYSeries2 = XYSeries(simpleTimePeriod0, True, True)
taskSeriesCollection0 = TaskSeriesCollection()
boolean0 = xYSeries2.isEmpty()
defaultTableXYDataset0 = DefaultTableXYDataset()
xYDatasetTableModel0 = XYDatasetTableModel(categoryTableXYDataset0)
boolean1 = simpleTimePeriod0.equals(categoryTableXYDataset0)
xYDataItem0 = xYSeries1.addOrUpdate((-1667.9426531), (-2398.038471))
categoryTableXYDataset1 = CategoryTableXYDataset()
xYSeries0.fireSeriesChanged()
xYDataItem1 = xYSeries0.addOrUpdate(0.0, 0.0)

# Test 2957
# --- translated method: test2957 ---
second0 = Second()
class0 = JClass("java.lang.Object")
spreadsheetDate0 = SpreadsheetDate(921)
date0 = spreadsheetDate0.toDate()
boolean0 = spreadsheetDate0.equals(date0)
simpleTimeZone0 = SimpleTimeZone(921, "")
regularTimePeriod0 = RegularTimePeriod.createInstance(class0, date0, simpleTimeZone0)
integer0 = Integer(1)
xYSeries0 = XYSeries(date0, True, False)
xYDataItem0 = xYSeries0.addOrUpdate_orig(1, 1)
xYDataItem1 = xYSeries0.addOrUpdate(JObject(1, JClass("java.lang.Number")), JObject(0, JClass("java.lang.Number")))

# Test 1723
# --- translated method: test1723 ---
simpleTimePeriod0 = SimpleTimePeriod(JLong(4), JLong(4))
xYSeries0 = XYSeries(simpleTimePeriod0, True)
integer0 = JLayeredPane.FRAME_CONTENT_LAYER
xYSeries0.add(JDouble(JLong(4)), JObject(integer0, JClass("java.lang.Number")))
xYSeries0.add((-1303.0), 1336.113415183913, True)
int0 = xYSeries0.getItemCount()
xYSeries0.add(JDouble(2), JObject(integer0, JClass("java.lang.Number")))
number0 = xYSeries0.getX(2)
object0 = xYSeries0.clone()
xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, number0)
boolean0 = simpleTimePeriod0.equals(JObject(None, JClass("java.lang.Object")))
xYSeries1 = XYSeries(simpleTimePeriod0, False, False)
double0 = 2422.4590046742
xYDataItem1 = xYSeries1.addOrUpdate(407.4194154, 2422.4590046742)
