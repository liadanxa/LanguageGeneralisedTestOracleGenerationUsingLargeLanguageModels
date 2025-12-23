# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Chart_1\FailingTests.java

from java.awt import BasicStroke
from java.awt import Color
from java.awt import Component
from java.awt import Graphics2D
from java.awt import Paint
from java.awt import Point
from java.awt import Rectangle
from java.awt import RenderingHints
from java.awt import ScrollPane
from java.awt import Shape
from java.awt import Stroke
from java.awt import SystemColor
from java.awt.geom import AffineTransform
from java.awt.geom import GeneralPath
from java.awt.geom import Point2D
from java.awt.image import AffineTransformOp
from java.awt.image import BufferedImage
from java.awt.image import IndexColorModel
from java.awt.image import Kernel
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
from java.sql import Connection
from java.text import DateFormat
from java.text import SimpleDateFormat
from java.time import Clock
from java.time import Instant
from java.time import LocalDate
from java.time import ZoneId
from java.time import ZonedDateTime
from java.time.chrono import HijrahDate
from java.time.chrono import MinguoDate
from java.util import ArrayDeque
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
from java.util import Vector
from javax.swing import JLayeredPane
from javax.swing import JPasswordField
from javax.swing import JProgressBar
from javax.swing import JTable
from javax.swing.border import AbstractBorder
from javax.swing.border import Border
from javax.swing.border import CompoundBorder
from org.jfree.chart import BufferedImageRenderingSource
from org.jfree.chart import ChartRenderingInfo
from org.jfree.chart import JFreeChart
from org.jfree.chart import LegendItem
from org.jfree.chart import LegendItemCollection
from org.jfree.chart import PolarChartPanel
from org.jfree.chart.annotations import CategoryAnnotation
from org.jfree.chart.annotations import CategoryLineAnnotation
from org.jfree.chart.annotations import CategoryTextAnnotation
from org.jfree.chart.axis import CategoryAnchor
from org.jfree.chart.axis import CategoryAxis
from org.jfree.chart.axis import CategoryAxis3D
from org.jfree.chart.axis import CyclicNumberAxis
from org.jfree.chart.axis import DateAxis
from org.jfree.chart.axis import ExtendedCategoryAxis
from org.jfree.chart.axis import LogAxis
from org.jfree.chart.axis import LogarithmicAxis
from org.jfree.chart.axis import ModuloAxis
from org.jfree.chart.axis import NumberAxis
from org.jfree.chart.axis import NumberAxis3D
from org.jfree.chart.axis import NumberTickUnit
from org.jfree.chart.axis import PeriodAxis
from org.jfree.chart.axis import SegmentedTimeline
from org.jfree.chart.axis import SubCategoryAxis
from org.jfree.chart.axis import ValueAxis
from org.jfree.chart.entity import EntityCollection
from org.jfree.chart.entity import StandardEntityCollection
from org.jfree.chart.event import AnnotationChangeListener
from org.jfree.chart.event import ChartChangeEventType
from org.jfree.chart.event import RendererChangeEvent
from org.jfree.chart.labels import CategoryItemLabelGenerator
from org.jfree.chart.labels import CategorySeriesLabelGenerator
from org.jfree.chart.labels import CategoryToolTipGenerator
from org.jfree.chart.labels import StandardCategorySeriesLabelGenerator
from org.jfree.chart.labels import StandardCategoryToolTipGenerator
from org.jfree.chart.plot import CategoryPlot
from org.jfree.chart.plot import CombinedDomainCategoryPlot
from org.jfree.chart.plot import CombinedRangeCategoryPlot
from org.jfree.chart.plot import DrawingSupplier
from org.jfree.chart.plot import IntervalMarker
from org.jfree.chart.plot import MeterPlot
from org.jfree.chart.plot import MultiplePiePlot
from org.jfree.chart.plot import Plot
from org.jfree.chart.plot import PlotOrientation
from org.jfree.chart.plot import PlotRenderingInfo
from org.jfree.chart.plot import WaferMapPlot
from org.jfree.chart.renderer import AbstractRenderer
from org.jfree.chart.renderer import WaferMapRenderer
from org.jfree.chart.renderer.category import AreaRenderer
from org.jfree.chart.renderer.category import BarRenderer
from org.jfree.chart.renderer.category import BarRenderer3D
from org.jfree.chart.renderer.category import BoxAndWhiskerRenderer
from org.jfree.chart.renderer.category import CategoryItemRendererState
from org.jfree.chart.renderer.category import CategoryStepRenderer
from org.jfree.chart.renderer.category import DefaultCategoryItemRenderer
from org.jfree.chart.renderer.category import GanttRenderer
from org.jfree.chart.renderer.category import GroupedStackedBarRenderer
from org.jfree.chart.renderer.category import IntervalBarRenderer
from org.jfree.chart.renderer.category import LayeredBarRenderer
from org.jfree.chart.renderer.category import LevelRenderer
from org.jfree.chart.renderer.category import LineAndShapeRenderer
from org.jfree.chart.renderer.category import LineRenderer3D
from org.jfree.chart.renderer.category import MinMaxCategoryRenderer
from org.jfree.chart.renderer.category import ScatterRenderer
from org.jfree.chart.renderer.category import StackedAreaRenderer
from org.jfree.chart.renderer.category import StackedBarRenderer
from org.jfree.chart.renderer.category import StackedBarRenderer3D
from org.jfree.chart.renderer.category import StatisticalBarRenderer
from org.jfree.chart.renderer.category import StatisticalLineAndShapeRenderer
from org.jfree.chart.renderer.category import WaterfallBarRenderer
from org.jfree.chart.renderer.xy import XYBoxAndWhiskerRenderer
from org.jfree.chart.text import TextBlock
from org.jfree.chart.text import TextBox
from org.jfree.chart.urls import CategoryURLGenerator
from org.jfree.chart.urls import StandardCategoryURLGenerator
from org.jfree.chart.util import GradientPaintTransformer
from org.jfree.chart.util import Layer
from org.jfree.chart.util import LengthAdjustmentType
from org.jfree.chart.util import RectangleAnchor
from org.jfree.chart.util import RectangleInsets
from org.jfree.chart.util import StandardGradientPaintTransformer
from org.jfree.data import Range
from org.jfree.data.category import CategoryDataset
from org.jfree.data.category import DefaultCategoryDataset
from org.jfree.data.category import DefaultIntervalCategoryDataset
from org.jfree.data.gantt import TaskSeriesCollection
from org.jfree.data.general import DefaultValueDataset
from org.jfree.data.jdbc import JDBCCategoryDataset
from org.jfree.data.jdbc import JDBCXYDataset
from org.jfree.data.statistics import DefaultMultiValueCategoryDataset
from org.jfree.data.statistics import DefaultStatisticalCategoryDataset
from org.jfree.data.time import Day
from org.jfree.data.time import FixedMillisecond
from org.jfree.data.time import Hour
from org.jfree.data.time import Millisecond
from org.jfree.data.time import Minute
from org.jfree.data.time import Month
from org.jfree.data.time import Quarter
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

# Test 25279
# --- translated method: test25279 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, 2, True)
byteArray0 = JArrayJObject((4), JClass("JByte"))
byteArray0[0] = JByte(17)
byteArray0[1] = JByte(0)
byteArray0[3] = JByte((-55))
boolean0 = FileSystemHandling.appendDataToFile(JObject(None, JClass("java.io.File")), byteArray0)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean1 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean2 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(243, "4^3")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("4^3")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0)
statisticalBarRenderer2 = StatisticalBarRenderer()
categoryPlot1 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(combinedRangeCategoryPlot0, JObject(None, JClass("org.jfree.data.category.CategoryDataset")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 25272
# --- translated method: test25272 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(243, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.toString()
point0 = Point(6, (-785))
logAxis0 = LogAxis("Null 'plot' argument.")
numberTickUnit1 = logAxis0.getTickUnit()
categoryAxis0 = CategoryAxis("Y.U~")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, logAxis0, statisticalLineAndShapeRenderer0)
categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(categoryPlot0, JObject(None, JClass("org.jfree.data.category.CategoryDataset")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 25269
# --- translated method: test25269 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
standardCategoryURLGenerator0 = StandardCategoryURLGenerator()
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(3178, JObject(standardCategoryURLGenerator0, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalLineAndShapeRenderer0.getSeriesURLGenerator(1)
statisticalBarRenderer0.setSeriesURLGenerator(394, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(394, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("xq_Ouc!uM]I6CX")
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), JObject(None, JClass("org.jfree.chart.axis.CategoryAxis")), cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer0.getLegendItems_original()
object0 = statisticalLineAndShapeRenderer0.clone()
boolean2 = statisticalBarRenderer1.equals(object0)
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setCompletePaint(categoryAxis0.DEFAULT_AXIS_LABEL_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 25230
# --- translated method: test25230 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6)
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(0.0, "R/6Ft")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = cyclicNumberAxis0.DEFAULT_TICK_UNIT.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis(JObject(None, JClass("java.lang.String")))
categoryAxis0.setTickMarkStroke(cyclicNumberAxis0.DEFAULT_AXIS_LINE_STROKE)
statisticalLineAndShapeRenderer0.clearSeriesStrokes(True)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
statisticalBarRenderer2 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer2.getLegendItems_original()
ganttRenderer0 = GanttRenderer()
boolean2 = ganttRenderer0.hasListener(categoryPlot0)
ganttRenderer0.setCompletePaint(statisticalBarRenderer1.DEFAULT_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 25227
# --- translated method: test25227 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6)
statisticalBarRenderer0.setSeriesURLGenerator(694, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(JDouble(statisticalBarRenderer0.ZERO), "ItemLabelGenerator not cloneable.")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.valueToString((-1806.3111910271764))
string1 = numberTickUnit0.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("R/6Ft")
cyclicNumberAxis0.setTickMarkOutsideLength(JFloat(0.0))
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer0.getLegendItems_original()
ganttRenderer0 = GanttRenderer()
systemColor0 = SystemColor.text
ganttRenderer0.setShadowPaint(systemColor0)
ganttRenderer0.setCompletePaint(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 25101
# --- translated method: test25101 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original()
categoryURLGenerator0 = statisticalBarRenderer0.getBaseURLGenerator()
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(3, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator1 = statisticalBarRenderer0.getSeriesURLGenerator((-1303))
statisticalBarRenderer1.setSeriesURLGenerator(5, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(3.0, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("Null 'orientation' argument.")
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE)
millisecond0 = Millisecond()
periodAxis0 = PeriodAxis(JObject(None, JClass("java.lang.String")), millisecond0, millisecond0)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, periodAxis0, statisticalBarRenderer0)
categoryAxis3D0 = CategoryAxis3D()
categoryPlot1 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis3D0, periodAxis0, statisticalLineAndShapeRenderer0)
categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(categoryPlot0, JObject(None, JClass("org.jfree.data.category.CategoryDataset")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24970
# --- translated method: test24970 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original()
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer1.getSeriesURLGenerator(4)
statisticalBarRenderer1.setSeriesURLGenerator(3, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(1.0, "ItemLabelGenerator not cloneable.")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = cyclicNumberAxis0.DEFAULT_TICK_UNIT.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = new CategoryAxis("4+(9GVDlp~b7pXP,Lpq")
categoryAxis0.setTickMarkStroke(cyclicNumberAxis0.DEFAULT_ADVANCE_LINE_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer2 = StatisticalBarRenderer()
legendItemCollection2 = statisticalBarRenderer2.getLegendItems_original()
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setAutoPopulateSeriesFillPaint(False)
ganttRenderer0.setCompletePaint(statisticalBarRenderer2.DEFAULT_VALUE_LABEL_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24939
# --- translated method: test24939 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6)
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(0.0, "R/6Ft")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
boolean2 = numberTickUnit0.equals(JObject(None, JClass("java.lang.Object")))
string0 = cyclicNumberAxis0.DEFAULT_TICK_UNIT.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis(JObject(None, JClass("java.lang.String")))
categoryAxis0.setTickMarkStroke(cyclicNumberAxis0.DEFAULT_AXIS_LINE_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
statisticalBarRenderer2 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer2.getLegendItems_original()
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setCompletePaint(statisticalBarRenderer1.DEFAULT_PAINT)
ganttRenderer0.setEndPercent(0.2)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24936
# --- translated method: test24936 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(243, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.toString()
point0 = Point(6, (-785))
logAxis0 = LogAxis("Null 'plot' argument.")
numberTickUnit1 = logAxis0.getTickUnit()
categoryAxis0 = CategoryAxis("Y.U~")
xYBoxAndWhiskerRenderer0 = XYBoxAndWhiskerRenderer()
boolean2 = categoryAxis0.hasListener(xYBoxAndWhiskerRenderer0)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, logAxis0, statisticalLineAndShapeRenderer0)
categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(categoryPlot0, JObject(None, JClass("org.jfree.data.category.CategoryDataset")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24921
# --- translated method: test24921 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, 2, True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalLineAndShapeRenderer0.setBaseLegendTextFont(statisticalBarRenderer0.DEFAULT_VALUE_LABEL_FONT)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean0 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(243, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("Y.U~")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0)
statisticalBarRenderer2 = StatisticalBarRenderer()
categoryPlot1 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(combinedRangeCategoryPlot0, JObject(None, JClass("org.jfree.data.category.CategoryDataset")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24886
# --- translated method: test24886 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, 2, True)
byteArray0 = JArrayJObject((4), JClass("JByte"))
byteArray0[0] = JByte(17)
byteArray0[1] = JByte(0)
byteArray0[2] = JByte((-36))
byteArray0[3] = JByte((-55))
boolean0 = FileSystemHandling.appendDataToFile(JObject(None, JClass("java.io.File")), byteArray0)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean1 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean2 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(243, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("Y.U~")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0)
statisticalBarRenderer2 = StatisticalBarRenderer()
categoryPlot1 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(combinedRangeCategoryPlot0, JObject(None, JClass("org.jfree.data.category.CategoryDataset")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24875
# --- translated method: test24875 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
standardCategoryURLGenerator0 = StandardCategoryURLGenerator()
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(3178, JObject(standardCategoryURLGenerator0, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalLineAndShapeRenderer0.getSeriesURLGenerator(1)
statisticalBarRenderer0.setSeriesURLGenerator(394, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(394, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("xq_Ouc!uM]I6CX")
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), JObject(None, JClass("org.jfree.chart.axis.CategoryAxis")), cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer0.getLegendItems_original()
object0 = statisticalLineAndShapeRenderer0.clone()
boolean2 = statisticalBarRenderer1.equals(object0)
ganttRenderer0 = GanttRenderer()
ganttRenderer1 = GanttRenderer()
ganttRenderer1.setCompletePaint(categoryAxis0.DEFAULT_AXIS_LABEL_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24853
# --- translated method: test24853 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
standardCategoryURLGenerator0 = StandardCategoryURLGenerator()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalLineAndShapeRenderer0.getSeriesURLGenerator(1)
statisticalBarRenderer0.setSeriesURLGenerator(394, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(394, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("xq_Ouc!uM]I6CX")
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), JObject(None, JClass("org.jfree.chart.axis.CategoryAxis")), cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer0.getLegendItems_original()
object0 = statisticalLineAndShapeRenderer0.clone()
boolean2 = statisticalBarRenderer1.equals(object0)
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setCompletePaint(categoryAxis0.DEFAULT_AXIS_LABEL_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24784
# --- translated method: test24784 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
BarRenderer.setDefaultShadowsVisible(False)
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
statisticalBarRenderer1.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(JDouble(statisticalBarRenderer1.ZERO), "Y.U~")
statisticalLineAndShapeRenderer0.setSeriesLinesVisible(500, False)
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("defects4j.instrumentation.enabled")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer2 = StatisticalBarRenderer()
categoryPlot1 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer2)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(categoryPlot1, JObject(None, JClass("org.jfree.data.category.CategoryDataset")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24693
# --- translated method: test24693 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(694)
statisticalBarRenderer0.setSeriesURLGenerator(694, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(JDouble(statisticalBarRenderer0.ZERO), "ItemLabelGenerator not cloneable.")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("R/6Ft")
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer0.getLegendItems_original()
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setCompletePaint(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24564
# --- translated method: test24564 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6)
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(0.0, "R/6Ft")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = cyclicNumberAxis0.DEFAULT_TICK_UNIT.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis(JObject(None, JClass("java.lang.String")))
categoryAxis0.setTickMarkStroke(cyclicNumberAxis0.DEFAULT_AXIS_LINE_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
statisticalBarRenderer2 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer2.getLegendItems_original()
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setCompletePaint(statisticalBarRenderer1.DEFAULT_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24540
# --- translated method: test24540 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6)
statisticalBarRenderer0.setSeriesURLGenerator(694, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(JDouble(statisticalBarRenderer0.ZERO), "ItemLabelGenerator not cloneable.")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.valueToString((-1806.3111910271764))
string1 = numberTickUnit0.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("R/6Ft")
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer0.getLegendItems_original()
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setCompletePaint(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24511
# --- translated method: test24511 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), False)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(243, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.toString()
point0 = Point(6, (-785))
logAxis0 = LogAxis("Null 'plot' argument.")
numberTickUnit1 = logAxis0.getTickUnit()
categoryAxis0 = CategoryAxis("Y.U~")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, logAxis0, statisticalLineAndShapeRenderer0)
categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(categoryPlot0, JObject(None, JClass("org.jfree.data.category.CategoryDataset")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24408
# --- translated method: test24408 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, (-1719), True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(264)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(264, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.toString()
point0 = Point(6, (-785))
logAxis0 = LogAxis("Null 'plot' argument.")
numberTickUnit1 = logAxis0.getTickUnit()
categoryAxis0 = CategoryAxis("Y.U~")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, logAxis0, statisticalLineAndShapeRenderer0)
categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(categoryPlot0, JObject(None, JClass("org.jfree.data.category.CategoryDataset")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24372
# --- translated method: test24372 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, 2, True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(243, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("Y.U~")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0)
statisticalBarRenderer2 = StatisticalBarRenderer()
categoryPlot1 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(combinedRangeCategoryPlot0, JObject(None, JClass("org.jfree.data.category.CategoryDataset")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24324
# --- translated method: test24324 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6)
statisticalBarRenderer0.setSeriesURLGenerator(694, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(JDouble(statisticalBarRenderer0.ZERO), "ItemLabelGenerator not cloneable.")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("R/6Ft")
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer0.getLegendItems_original()
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setCompletePaint(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24197
# --- translated method: test24197 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
legendItemCollection0 = statisticalBarRenderer0.getLegendItems_original()
categoryItemLabelGenerator0 = statisticalBarRenderer0.getItemLabelGenerator(2, 2, True)
statisticalLineAndShapeRenderer0.setSeriesItemLabelGenerator(2, JObject(None, JClass("org.jfree.chart.labels.CategoryItemLabelGenerator")), True)
statisticalLineAndShapeRenderer0.setBaseLegendTextFont(statisticalBarRenderer0.DEFAULT_VALUE_LABEL_FONT)
statisticalBarRenderer1 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(243)
statisticalLineAndShapeRenderer0.setSeriesURLGenerator(2, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer1.setSeriesURLGenerator(1, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(243, "Y.U~")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("Y.U~")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalBarRenderer0)
statisticalBarRenderer2 = StatisticalBarRenderer()
categoryPlot1 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
categoryAxis1 = statisticalLineAndShapeRenderer0.getDomainAxis(combinedRangeCategoryPlot0, JObject(None, JClass("org.jfree.data.category.CategoryDataset")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24129
# --- translated method: test24129 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6)
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(JDouble(statisticalBarRenderer0.ZERO), "ItemLabelGenerator not cloneable.")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("R/6Ft")
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer0.getLegendItems_original()
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setCompletePaint(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 24081
# --- translated method: test24081 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
legendItemCollection0 = statisticalLineAndShapeRenderer0.getLegendItems()
boolean0 = statisticalLineAndShapeRenderer0.getBaseShapesFilled()
statisticalBarRenderer0 = StatisticalBarRenderer()
categoryURLGenerator0 = statisticalBarRenderer0.getSeriesURLGenerator(6)
statisticalBarRenderer0.setSeriesURLGenerator(694, JObject(None, JClass("org.jfree.chart.urls.CategoryURLGenerator")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
cyclicNumberAxis0 = CyclicNumberAxis(JDouble(statisticalBarRenderer0.ZERO), "R/6Ft")
numberTickUnit0 = NumberAxis.DEFAULT_TICK_UNIT
string0 = numberTickUnit0.toString()
cyclicNumberAxis0.setTickUnit(numberTickUnit0)
categoryAxis0 = CategoryAxis("R/6Ft")
categoryAxis0.setTickMarkStroke(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_STROKE)
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis0, cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
statisticalBarRenderer1 = StatisticalBarRenderer()
legendItemCollection1 = statisticalBarRenderer0.getLegendItems_original()
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setCompletePaint(statisticalLineAndShapeRenderer0.DEFAULT_OUTLINE_PAINT)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 17725
# --- translated method: test17725 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
cyclicNumberAxis0 = CyclicNumberAxis(JDouble(statisticalLineAndShapeRenderer0.ZERO), "R/6Ft")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), JObject(None, JClass("org.jfree.chart.axis.CategoryAxis")), cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
categoryAxis0 = statisticalLineAndShapeRenderer0.getDomainAxis(categoryPlot0, JObject(None, JClass("org.jfree.data.category.CategoryDataset")))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 21125
# --- translated method: test21125 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
cyclicNumberAxis0 = CyclicNumberAxis(JDouble(statisticalLineAndShapeRenderer0.ZERO), "WPn@@")
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), JObject(None, JClass("org.jfree.chart.axis.CategoryAxis")), cyclicNumberAxis0, statisticalLineAndShapeRenderer0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalLineAndShapeRenderer0.getLegendItems()

# Test 21949
# --- translated method: test21949 ---
levelRenderer0 = LevelRenderer()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 5669
# --- translated method: test5669 ---
areaRenderer0 = AreaRenderer()
categoryTextAnnotation0 = CategoryTextAnnotation("7C4`a", "7C4`a", JDouble(areaRenderer0.ZERO))
cyclicNumberAxis0 = CyclicNumberAxis(JDouble(areaRenderer0.ZERO), "fCDXJ +d-/,Qdo{w")
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
categoryAxis0 = CategoryAxis()
categoryPlot0 = CategoryPlot(defaultStatisticalCategoryDataset0, categoryAxis0, cyclicNumberAxis0, areaRenderer0)
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems()
shape0 = levelRenderer0.getLegendShape(10)
legendItemCollection1 = areaRenderer0.getLegendItems_original()
categoryToolTipGenerator0 = levelRenderer0.getSeriesToolTipGenerator(3)
subCategoryAxis0 = SubCategoryAxis("mk4?!j5d|N5w!~H")
cyclicNumberAxis1 = CyclicNumberAxis(0.05, "DomainOrder.DESCENDING")
defaultStatisticalCategoryDataset1 = DefaultStatisticalCategoryDataset()
categoryPlot1 = CategoryPlot(defaultStatisticalCategoryDataset1, categoryAxis0, cyclicNumberAxis0, areaRenderer0)
levelRenderer1 = LevelRenderer()
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot(categoryAxis0)
standardEntityCollection0 = StandardEntityCollection()
chartRenderingInfo0 = ChartRenderingInfo(standardEntityCollection0)
plotRenderingInfo0 = chartRenderingInfo0.getPlotInfo()
scrollPane0 = None
scrollPane0 = ScrollPane()
} catch(Throwable t) {
verifyOracleException(t)

# Test 3
# --- translated method: test3 ---
levelRenderer0 = LevelRenderer()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 3954
# --- translated method: test3954 ---
levelRenderer0 = LevelRenderer()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 3
# --- translated method: test3 ---
levelRenderer0 = LevelRenderer()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 3954
# --- translated method: test3954 ---
levelRenderer0 = LevelRenderer()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 3
# --- translated method: test3_dup1 ---
levelRenderer0 = LevelRenderer()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 3
# --- translated method: test3_dup2 ---
levelRenderer0 = LevelRenderer()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 3
# --- translated method: test3_dup3 ---
levelRenderer0 = LevelRenderer()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 57933
# --- translated method: test57933 ---
levelRenderer0 = LevelRenderer()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 3
# --- translated method: test3_dup4 ---
levelRenderer0 = LevelRenderer()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2872
# --- translated method: test2872 ---
boolean0 = BarRenderer.getDefaultShadowsVisible()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("Null 'paint' argument.")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2856
# --- translated method: test2856 ---
lineRenderer3D0 = LineRenderer3D()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("w6<")
levelRenderer0.setBaseLegendTextPaint(lineRenderer3D0.DEFAULT_PAINT)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
statisticalBarRenderer0 = StatisticalBarRenderer()
statisticalBarRenderer0.setErrorIndicatorStroke(lineRenderer3D0.DEFAULT_STROKE)
lineRenderer3D0.setXOffset(0.2)
scatterRenderer0 = ScatterRenderer()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2838
# --- translated method: test2838 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
fileSystemHandling0 = FileSystemHandling()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
meterPlot0 = MeterPlot()
range0 = meterPlot0.getRange()
logarithmicAxis1 = LogarithmicAxis("N5]R:bXhkjMQ?_t")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis1)
combinedRangeCategoryPlot0.zoom(0.2)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2825
# --- translated method: test2825 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
ganttRenderer0 = GanttRenderer()
boolean0 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
logarithmicAxis1 = LogarithmicAxis("")
logarithmicAxis1.centerRange(0.05)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis1)
levelRenderer0.setPlot(combinedRangeCategoryPlot1)
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = ""
stringArray0[1] = ""
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray0[5] = ""
stringArray0[6] = ""
stringArray0[7] = ""
categoryPlot0 = CategoryPlot()
levelRenderer0.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2824
# --- translated method: test2824 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
ganttRenderer0 = GanttRenderer()
boolean0 = FileSystemHandling.setPermissions(JObject(None, JClass("java.io.File")), True, False, True)
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
boolean2 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
logarithmicAxis1 = LogarithmicAxis("")
logarithmicAxis1.centerRange(0.05)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis1)
levelRenderer0.setPlot(combinedRangeCategoryPlot1)
logarithmicAxis1.setRangeWithMargins(0.0, 1.0E-100)
stringArray0 = JArray(JClass("java.lang.String"))(8)
stringArray0[0] = ""
stringArray0[1] = ""
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray0[5] = ""
stringArray0[6] = ""
stringArray0[7] = ""
categoryPlot0 = CategoryPlot()
levelRenderer0.setPlot(combinedRangeCategoryPlot1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2810
# --- translated method: test2810 ---
lineRenderer3D0 = LineRenderer3D()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("w6<")
levelRenderer0.setBaseLegendTextPaint(lineRenderer3D0.DEFAULT_PAINT)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2797
# --- translated method: test2797 ---
boolean0 = BarRenderer.getDefaultShadowsVisible()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
cyclicNumberAxis0 = CyclicNumberAxis(4877.470678, 0.0, "+ j7s")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(cyclicNumberAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2795
# --- translated method: test2795 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
ganttRenderer0 = GanttRenderer()
boolean0 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
logarithmicAxis1 = LogarithmicAxis("")
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis1)
levelRenderer0.setPlot(combinedRangeCategoryPlot1)
stringArray0 = JArray(JClass("java.lang.String"))(9)
stringArray0[0] = ""
stringArray0[1] = ""
stringArray0[2] = ""
stringArray0[3] = ""
stringArray0[4] = ""
stringArray0[5] = ""
stringArray0[6] = ""
categoryPlot0 = CategoryPlot()
levelRenderer0.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2728
# --- translated method: test2728 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
fileSystemHandling0 = FileSystemHandling()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
meterPlot0 = MeterPlot()
range0 = meterPlot0.getRange()
logarithmicAxis0.setRange(range0, True, True)
levelRenderer0.setBaseLegendTextPaint(logarithmicAxis0.DEFAULT_TICK_MARK_PAINT)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
categoryPlot0 = CategoryPlot()
levelRenderer0.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2709
# --- translated method: test2709 ---
boolean0 = BarRenderer.getDefaultShadowsVisible()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("+ j7s")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot0.zoom(2.302585092994046)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2693
# --- translated method: test2693 ---
levelRenderer0 = LevelRenderer()
levelRenderer0.setAutoPopulateSeriesStroke(False)
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setItemMargin(340.0)
cyclicNumberAxis0 = CyclicNumberAxis(1.0E-8)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(cyclicNumberAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2650
# --- translated method: test2650 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
ganttRenderer0 = GanttRenderer()
boolean0 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
logarithmicAxis1 = LogarithmicAxis(JObject(None, JClass("java.lang.String")))
logarithmicAxis1.centerRange(0.05)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis1)
levelRenderer0.setPlot(combinedRangeCategoryPlot1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2625
# --- translated method: test2625 ---
lineRenderer3D0 = LineRenderer3D()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("+ j7s")
jDBCXYDataset0 = JDBCXYDataset(JObject(None, JClass("java.sql.Connection")))
range0 = jDBCXYDataset0.getRangeBounds(True)
logarithmicAxis0.setRange(range0, True, True)
levelRenderer0.setBaseLegendTextPaint(lineRenderer3D0.DEFAULT_VALUE_LABEL_PAINT)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
categoryPlot0 = CategoryPlot()
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2542
# --- translated method: test2542 ---
fileSystemHandling0 = FileSystemHandling()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("Null 'generator' argument.")
logAxis0 = LogAxis()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logAxis0)
combinedRangeCategoryPlot0.zoom((-1825.5))
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2528
# --- translated method: test2528 ---
lineRenderer3D0 = LineRenderer3D()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("+ j7s")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot0.zoom((-115.95))
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2492
# --- translated method: test2492 ---
lineRenderer3D0 = LineRenderer3D()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("w6<")
levelRenderer0.setBaseLegendTextPaint(lineRenderer3D0.DEFAULT_PAINT)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
statisticalBarRenderer0 = StatisticalBarRenderer()
statisticalBarRenderer0.setErrorIndicatorStroke(lineRenderer3D0.DEFAULT_STROKE)
lineRenderer3D0.setXOffset(0.2)
categoryPlot0 = CategoryPlot()
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2472
# --- translated method: test2472 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
ganttRenderer0 = GanttRenderer()
boolean0 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
stroke0 = combinedRangeCategoryPlot0.getOutlineStroke()
categoryLineAnnotation0 = CategoryLineAnnotation(0.2, JFloat(2.0), True, 3.0, combinedRangeCategoryPlot0.DEFAULT_OUTLINE_PAINT, stroke0)
boolean2 = levelRenderer0.removeAnnotation(categoryLineAnnotation0)
logarithmicAxis1 = LogarithmicAxis("")
logarithmicAxis1.centerRange(0.05)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis1)
levelRenderer0.setPlot(combinedRangeCategoryPlot1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2450
# --- translated method: test2450 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
fileSystemHandling0 = FileSystemHandling()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
meterPlot0 = MeterPlot()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2452
# --- translated method: test2452 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
defaultValueDataset0 = DefaultValueDataset(JDouble(levelRenderer0.ZERO))
meterPlot0 = MeterPlot(defaultValueDataset0)
range0 = meterPlot0.getRange()
logarithmicAxis0.setRange(range0, True, True)
levelRenderer0.setBaseLegendTextPaint(meterPlot0.DEFAULT_OUTLINE_PAINT)
categoryPlot0 = CategoryPlot()
levelRenderer0.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2371
# --- translated method: test2371 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
ganttRenderer0 = GanttRenderer()
ganttRenderer0.setItemMargin(340.0)
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalLineAndShapeRenderer0.setBaseShapesFilled(False)
statisticalLineAndShapeRenderer1 = StatisticalLineAndShapeRenderer()
statisticalLineAndShapeRenderer1.setUseSeriesOffset(True)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis0)
categoryPlot0 = CategoryPlot()
levelRenderer0.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2280
# --- translated method: test2280 ---
lineRenderer3D0 = LineRenderer3D()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("w6<")
levelRenderer0.setBaseLegendTextPaint(lineRenderer3D0.DEFAULT_PAINT)
logarithmicAxis1 = LogarithmicAxis("")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot0.zoom(500)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2267
# --- translated method: test2267 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
levelRenderer0.setBaseLegendTextPaint(logarithmicAxis0.DEFAULT_TICK_MARK_PAINT)
logarithmicAxis1 = LogarithmicAxis("]|y/D+k8^")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis1)
combinedRangeCategoryPlot0.zoom(JFloat(2.0))
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2266
# --- translated method: test2266 ---
boolean0 = BarRenderer.getDefaultShadowsVisible()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
cyclicNumberAxis0 = CyclicNumberAxis(4877.470678, 0.0, "+ j7s")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(cyclicNumberAxis0)
combinedRangeCategoryPlot0.zoom(0.05)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2253
# --- translated method: test2253 ---
boolean0 = BarRenderer.getDefaultShadowsVisible()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("+ j7s")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot0.zoom(255.0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2071
# --- translated method: test2071 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 1946
# --- translated method: test1946 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
ganttRenderer0 = GanttRenderer()
boolean0 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
boolean1 = FileSystemHandling.shouldThrowIOException(JObject(None, JClass("java.io.File")))
logarithmicAxis1 = LogarithmicAxis("")
logarithmicAxis1.centerRange(0.05)
combinedRangeCategoryPlot1 = CombinedRangeCategoryPlot(logarithmicAxis1)
levelRenderer0.setPlot(combinedRangeCategoryPlot1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 1903
# --- translated method: test1903 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
fileSystemHandling0 = FileSystemHandling()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
meterPlot0 = MeterPlot()
range0 = meterPlot0.getRange()
logarithmicAxis0.setRange(range0, True, True)
levelRenderer0.setBaseLegendTextPaint(logarithmicAxis0.DEFAULT_TICK_MARK_PAINT)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
combinedRangeCategoryPlot0.zoom(1.0E-100)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 1900
# --- translated method: test1900 ---
boolean0 = BarRenderer.getDefaultShadowsVisible()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("+ j7s")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot0.zoom(JFloat(0.0))
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 541
# --- translated method: test541 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
levelRenderer0.setBaseLegendTextPaint(logarithmicAxis0.DEFAULT_TICK_MARK_PAINT)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot0.zoom(1.0E-100)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 2710
# --- translated method: test2710 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot0.zoom(2.302585092994046)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 3419
# --- translated method: test3419 ---
boolean0 = BarRenderer.getDefaultShadowsVisible()
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(JObject(None, JClass("org.jfree.chart.axis.ValueAxis")))
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 3505
# --- translated method: test3505 ---
levelRenderer0 = LevelRenderer()
legendItemCollection0 = levelRenderer0.getLegendItems_original()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
combinedRangeCategoryPlot0.zoom(1.0E-100)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 3
# --- translated method: test3_dup5 ---
levelRenderer0 = LevelRenderer()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 3
# --- translated method: test3_dup6 ---
levelRenderer0 = LevelRenderer()
logarithmicAxis0 = LogarithmicAxis("org.jfree.chart.title.Title")
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(logarithmicAxis0)
levelRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
levelRenderer0.getLegendItems()

# Test 119419
# --- translated method: test119419 ---
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot()
boxAndWhiskerRenderer0.setPlot(combinedDomainCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
boxAndWhiskerRenderer0.getLegendItems()

# Test 11841
# --- translated method: test11841 ---
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
categoryPlot0 = CategoryPlot()
boxAndWhiskerRenderer0.setPlot(categoryPlot0)
boxAndWhiskerRenderer1 = BoxAndWhiskerRenderer()
legendItemCollection0 = boxAndWhiskerRenderer1.getLegendItems_original()
legendItemCollection1 = boxAndWhiskerRenderer1.getLegendItems_original()
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
boxAndWhiskerRenderer0.getLegendItems()

# Test 27207
# --- translated method: test27207 ---
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
boolean0 = BarRenderer.getDefaultShadowsVisible()
groupedStackedBarRenderer0 = GroupedStackedBarRenderer()
legendItemCollection0 = groupedStackedBarRenderer0.getLegendItems_original()
legendItemCollection1 = groupedStackedBarRenderer0.getLegendItems()
categoryAxis3D0 = CategoryAxis3D()
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot(categoryAxis3D0)
standardCategorySeriesLabelGenerator0 = StandardCategorySeriesLabelGenerator()
groupedStackedBarRenderer0.setLegendItemLabelGenerator(standardCategorySeriesLabelGenerator0)
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
mockDate0 = Date()
timeZone0 = TimeZone.getTimeZone("E")
locale0 = Locale.CANADA
quarter0 = Quarter(mockDate0, timeZone0, locale0)
mockDate1 = JObject(DateAxis.DEFAULT_ANCHOR_DATE, JClass("java.util.Date"))
year0 = Year(mockDate1, timeZone0)
week0 = Week(3, year0)
periodAxis0 = PeriodAxis("E", quarter0, week0, timeZone0, locale0)
categoryPlot0 = CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, groupedStackedBarRenderer0)
groupedStackedBarRenderer0.setPlot(categoryPlot0)
categoryToolTipGenerator0 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(1)
vector0 = Vector()
arrayDeque0 = ArrayDeque()
categoryPlot0.setRangeMinorGridlinePaint(boxAndWhiskerRenderer0.DEFAULT_VALUE_LABEL_PAINT)
boolean1 = arrayDeque0.add(locale0)
locale1 = Locale.lookup(vector0, arrayDeque0)
legendItemCollection2 = groupedStackedBarRenderer0.getLegendItems()
lineRenderer3D0 = LineRenderer3D()
multiplePiePlot0 = MultiplePiePlot()
dateAxis0 = DateAxis("{0}", timeZone0)
groupedStackedBarRenderer0.setPlot(categoryPlot0)
categoryToolTipGenerator1 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(62)
legendItemCollection3 = groupedStackedBarRenderer0.getLegendItems()
combinedDomainCategoryPlot1 = CombinedDomainCategoryPlot()
groupedStackedBarRenderer0.setPlot(combinedDomainCategoryPlot1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
groupedStackedBarRenderer0.getLegendItems()

# Test 26884
# --- translated method: test26884 ---
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
boolean0 = BarRenderer.getDefaultShadowsVisible()
groupedStackedBarRenderer0 = GroupedStackedBarRenderer()
legendItemCollection0 = groupedStackedBarRenderer0.getLegendItems_original()
categoryAxis3D0 = CategoryAxis3D()
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot(categoryAxis3D0)
standardCategorySeriesLabelGenerator0 = StandardCategorySeriesLabelGenerator()
groupedStackedBarRenderer0.setLegendItemLabelGenerator(standardCategorySeriesLabelGenerator0)
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
mockDate0 = Date()
timeZone0 = TimeZone.getTimeZone("E")
locale0 = Locale.KOREA
quarter0 = Quarter(mockDate0, timeZone0, locale0)
mockDate1 = JObject(DateAxis.DEFAULT_ANCHOR_DATE, JClass("java.util.Date"))
year0 = Year(mockDate1, timeZone0)
week0 = Week(3, year0)
periodAxis0 = PeriodAxis("E", quarter0, week0, timeZone0, locale0)
categoryPlot0 = CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, groupedStackedBarRenderer0)
groupedStackedBarRenderer0.setPlot(categoryPlot0)
categoryToolTipGenerator0 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(1)
legendItemCollection1 = groupedStackedBarRenderer0.getLegendItems()
categoryPlot1 = CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, boxAndWhiskerRenderer0)
jFreeChart0 = JFreeChart("/@Bed=5C", categoryPlot0)
categoryPlot2 = jFreeChart0.getCategoryPlot()
groupedStackedBarRenderer0.setPlot(categoryPlot2)
categoryToolTipGenerator1 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator((-349))
legendItemCollection2 = groupedStackedBarRenderer0.getLegendItems()
combinedDomainCategoryPlot1 = CombinedDomainCategoryPlot()
categoryPlot3 = CategoryPlot()
drawingSupplier0 = categoryPlot1.getDrawingSupplier()
categoryPlot3.setDrawingSupplier(drawingSupplier0)
groupedStackedBarRenderer0.setPlot(categoryPlot3)
defaultCategoryItemRenderer0 = DefaultCategoryItemRenderer()
boolean1 = defaultCategoryItemRenderer0.getSeriesShapesVisible((-349))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
groupedStackedBarRenderer0.getLegendItems()

# Test 24970
# --- translated method: test24970_dup1 ---
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
boolean0 = BarRenderer.getDefaultShadowsVisible()
groupedStackedBarRenderer0 = GroupedStackedBarRenderer()
legendItemCollection0 = groupedStackedBarRenderer0.getLegendItems_original()
categoryAxis3D0 = CategoryAxis3D()
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot(categoryAxis3D0)
standardCategorySeriesLabelGenerator0 = StandardCategorySeriesLabelGenerator()
groupedStackedBarRenderer0.setLegendItemLabelGenerator(standardCategorySeriesLabelGenerator0)
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
mockDate0 = Date()
timeZone0 = TimeZone.getTimeZone("E")
locale0 = Locale.CANADA
quarter0 = Quarter(mockDate0, timeZone0, locale0)
mockDate1 = JObject(DateAxis.DEFAULT_ANCHOR_DATE, JClass("java.util.Date"))
year0 = Year(mockDate1, timeZone0)
week0 = Week(3, year0)
periodAxis0 = PeriodAxis("E", quarter0, week0, timeZone0, locale0)
categoryPlot0 = CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, groupedStackedBarRenderer0)
groupedStackedBarRenderer0.setPlot(categoryPlot0)
categoryToolTipGenerator0 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(1)
legendItemCollection1 = groupedStackedBarRenderer0.getLegendItems()
categoryPlot1 = CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, boxAndWhiskerRenderer0)
jFreeChart0 = JFreeChart("/@Bed=5C", categoryPlot0)
categoryPlot2 = jFreeChart0.getCategoryPlot()
groupedStackedBarRenderer0.setPlot(categoryPlot2)
categoryToolTipGenerator1 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator((-349))
legendItemCollection2 = groupedStackedBarRenderer0.getLegendItems()
combinedDomainCategoryPlot1 = CombinedDomainCategoryPlot()
categoryPlot3 = CategoryPlot()
drawingSupplier0 = categoryPlot1.getDrawingSupplier()
categoryPlot3.setDrawingSupplier(drawingSupplier0)
groupedStackedBarRenderer0.setPlot(categoryPlot3)
defaultCategoryItemRenderer0 = DefaultCategoryItemRenderer()
boolean1 = defaultCategoryItemRenderer0.getSeriesShapesVisible((-349))
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
groupedStackedBarRenderer0.getLegendItems()

# Test 25961
# --- translated method: test25961 ---
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
boolean0 = BarRenderer.getDefaultShadowsVisible()
groupedStackedBarRenderer0 = GroupedStackedBarRenderer()
legendItemCollection0 = groupedStackedBarRenderer0.getLegendItems_original()
legendItemCollection1 = groupedStackedBarRenderer0.getLegendItems()
categoryAxis3D0 = CategoryAxis3D()
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot(categoryAxis3D0)
standardCategorySeriesLabelGenerator0 = StandardCategorySeriesLabelGenerator()
groupedStackedBarRenderer0.setLegendItemLabelGenerator(standardCategorySeriesLabelGenerator0)
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
mockDate0 = Date()
timeZone0 = TimeZone.getTimeZone("E")
locale0 = Locale.CANADA
quarter0 = Quarter(mockDate0, timeZone0, locale0)
mockDate1 = JObject(DateAxis.DEFAULT_ANCHOR_DATE, JClass("java.util.Date"))
year0 = Year(mockDate1, timeZone0)
week0 = Week(3, year0)
periodAxis0 = PeriodAxis("E", quarter0, week0, timeZone0, locale0)
categoryPlot0 = CategoryPlot(defaultMultiValueCategoryDataset0, categoryAxis3D0, periodAxis0, groupedStackedBarRenderer0)
groupedStackedBarRenderer0.setPlot(categoryPlot0)
categoryToolTipGenerator0 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(1)
vector0 = Vector()
arrayDeque0 = ArrayDeque()
boolean1 = arrayDeque0.add(locale0)
locale1 = Locale.lookup(vector0, arrayDeque0)
legendItemCollection2 = groupedStackedBarRenderer0.getLegendItems()
lineRenderer3D0 = LineRenderer3D()
multiplePiePlot0 = MultiplePiePlot()
dateAxis0 = DateAxis("{0}", timeZone0)
groupedStackedBarRenderer0.setPlot(categoryPlot0)
categoryToolTipGenerator1 = boxAndWhiskerRenderer0.getSeriesToolTipGenerator(62)
legendItemCollection3 = groupedStackedBarRenderer0.getLegendItems()
combinedDomainCategoryPlot1 = CombinedDomainCategoryPlot()
groupedStackedBarRenderer0.setPlot(combinedDomainCategoryPlot1)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
groupedStackedBarRenderer0.getLegendItems()

# Test 16168
# --- translated method: test16168 ---
boxAndWhiskerRenderer0 = BoxAndWhiskerRenderer()
groupedStackedBarRenderer0 = GroupedStackedBarRenderer()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
categoryLineAnnotation0 = CategoryLineAnnotation(boxAndWhiskerRenderer0.ZERO, 10, boxAndWhiskerRenderer0.ZERO, 0.0, boxAndWhiskerRenderer0.DEFAULT_VALUE_LABEL_PAINT, combinedRangeCategoryPlot0.DEFAULT_GRIDLINE_STROKE)
boolean0 = combinedRangeCategoryPlot0.removeAnnotation(JObject(categoryLineAnnotation0, JClass("org.jfree.chart.annotations.CategoryAnnotation")))
groupedStackedBarRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
groupedStackedBarRenderer0.getLegendItems()

# Test 22958
# --- translated method: test22958 ---
groupedStackedBarRenderer0 = GroupedStackedBarRenderer()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
groupedStackedBarRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
groupedStackedBarRenderer0.getLegendItems()

# Test 3284
# --- translated method: test3284 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
fileSystemHandling0 = FileSystemHandling()
basicStroke0 = JObject(WaferMapPlot.DEFAULT_CROSSHAIR_STROKE, JClass("java.awt.BasicStroke"))
minMaxCategoryRenderer0.setGroupStroke(basicStroke0)
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot()
minMaxCategoryRenderer0.setPlot(combinedDomainCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
minMaxCategoryRenderer0.getLegendItems()

# Test 28453
# --- translated method: test28453 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot()
minMaxCategoryRenderer0.setPlot(combinedDomainCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
minMaxCategoryRenderer0.getLegendItems()

# Test 15888
# --- translated method: test15888 ---
boolean0 = NetworkHandling.createRemoteTextFile(JObject(None, JClass("java.net.URL")), "org.jfree.chart.util.RectangleInsets")
statisticalBarRenderer0 = StatisticalBarRenderer()
lineRenderer3D0 = LineRenderer3D()
subCategoryAxis0 = new SubCategoryAxis("N!T[wr~UuG( };{>4fA")
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot(subCategoryAxis0)
lineRenderer3D0.setPlot(combinedDomainCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
lineRenderer3D0.getLegendItems()

# Test 15814
# --- translated method: test15814 ---
layeredBarRenderer0 = LayeredBarRenderer()
layeredBarRenderer0.setSeriesBarWidth(0, 292.5277)
subCategoryAxis0 = SubCategoryAxis("")
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot(subCategoryAxis0)
categoryTextAnnotation0 = CategoryTextAnnotation(" it is no IntervalXYDataset", JFloat(1.0), 0.05)
boolean0 = combinedDomainCategoryPlot0.removeAnnotation(JObject(categoryTextAnnotation0, JClass("org.jfree.chart.annotations.CategoryAnnotation")), True)
lineRenderer3D0 = LineRenderer3D()
lineRenderer3D0.setPlot(combinedDomainCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
lineRenderer3D0.getLegendItems()

# Test 15239
# --- translated method: test15239 ---
layeredBarRenderer0 = LayeredBarRenderer()
statisticalBarRenderer0 = StatisticalBarRenderer()
lineRenderer3D0 = LineRenderer3D()
subCategoryAxis0 = new SubCategoryAxis("N!T[wr~UuG( };{>4fA")
combinedDomainCategoryPlot0 = CombinedDomainCategoryPlot(subCategoryAxis0)
lineRenderer3D0.setPlot(combinedDomainCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
lineRenderer3D0.getLegendItems()

# Test 44070
# --- translated method: test44070 ---
lineRenderer3D0 = LineRenderer3D()
categoryPlot0 = CategoryPlot()
lineRenderer3D0.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
lineRenderer3D0.getLegendItems()

# Test 35164
# --- translated method: test35164 ---
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
scatterRenderer0 = ScatterRenderer()
range0 = Range(0.0, JDouble(scatterRenderer0.ZERO))
moduloAxis0 = ModuloAxis("j", range0)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(moduloAxis0)
scatterRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
scatterRenderer0.getLegendItems()

# Test 12806
# --- translated method: test12806 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
categoryLineAnnotation0 = CategoryLineAnnotation(minMaxCategoryRenderer0.ZERO, (-1600.27), minMaxCategoryRenderer0.ZERO, 460.4, minMaxCategoryRenderer0.DEFAULT_VALUE_LABEL_PAINT, minMaxCategoryRenderer0.DEFAULT_OUTLINE_STROKE)
layer0 = Layer.BACKGROUND
minMaxCategoryRenderer0.addAnnotation(JObject(categoryLineAnnotation0, JClass("org.jfree.chart.annotations.CategoryAnnotation")), layer0)
boolean0 = FileSystemHandling.shouldAllThrowIOExceptions()
legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems()
minMaxCategoryRenderer1 = MinMaxCategoryRenderer()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
minMaxCategoryRenderer1.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
minMaxCategoryRenderer1.getLegendItems()

# Test 12625
# --- translated method: test12625 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems()
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalLineAndShapeRenderer0.setUseOutlinePaint(False)
legendItemCollection1 = LegendItemCollection()
subCategoryAxis0 = SubCategoryAxis("")
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
minMaxCategoryRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
minMaxCategoryRenderer0.getLegendItems()

# Test 12556
# --- translated method: test12556 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
categoryLineAnnotation0 = CategoryLineAnnotation(minMaxCategoryRenderer0.ZERO, (-1600.27), minMaxCategoryRenderer0.ZERO, 460.4, minMaxCategoryRenderer0.DEFAULT_VALUE_LABEL_PAINT, minMaxCategoryRenderer0.DEFAULT_OUTLINE_STROKE)
layer0 = Layer.BACKGROUND
boolean0 = FileSystemHandling.shouldAllThrowIOExceptions()
legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems()
minMaxCategoryRenderer1 = MinMaxCategoryRenderer()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
minMaxCategoryRenderer1.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
minMaxCategoryRenderer1.getLegendItems()

# Test 12327
# --- translated method: test12327 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
byteArray0 = JArrayJObject((9), JClass("JByte"))
byteArray0[0] = JByte(19)
byteArray0[1] = JByte(1)
byteArray0[2] = JByte(32)
byteArray0[3] = JByte((-92))
byteArray0[4] = JByte(100)
byteArray0[5] = JByte((-47))
byteArray0[6] = JByte(23)
byteArray0[7] = JByte(118)
byteArray0[8] = JByte(79)
boolean0 = FileSystemHandling.appendDataToFile(JObject(None, JClass("java.io.File")), byteArray0)
legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems()
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
categoryPlot0 = CategoryPlot()
minMaxCategoryRenderer0.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
minMaxCategoryRenderer0.getLegendItems()

# Test 12166
# --- translated method: test12166 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
categoryLineAnnotation0 = CategoryLineAnnotation(minMaxCategoryRenderer0.ZERO, (-1600.27), minMaxCategoryRenderer0.ZERO, 460.4, minMaxCategoryRenderer0.DEFAULT_VALUE_LABEL_PAINT, minMaxCategoryRenderer0.DEFAULT_OUTLINE_STROKE)
layer0 = Layer.BACKGROUND
minMaxCategoryRenderer0.addAnnotation(JObject(categoryLineAnnotation0, JClass("org.jfree.chart.annotations.CategoryAnnotation")), layer0)
legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems()
minMaxCategoryRenderer1 = MinMaxCategoryRenderer()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
minMaxCategoryRenderer1.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
minMaxCategoryRenderer1.getLegendItems()

# Test 12454
# --- translated method: test12454 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems()
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
statisticalLineAndShapeRenderer0.setUseOutlinePaint(False)
legendItemCollection1 = statisticalLineAndShapeRenderer0.getLegendItems_original()
subCategoryAxis0 = SubCategoryAxis("")
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
categoryPlot0 = CategoryPlot(defaultStatisticalCategoryDataset0, subCategoryAxis0, JObject(None, JClass("org.jfree.chart.axis.ValueAxis")), statisticalLineAndShapeRenderer0)
minMaxCategoryRenderer0.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
minMaxCategoryRenderer0.getLegendItems()

# Test 12788
# --- translated method: test12788 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
legendItemCollection0 = minMaxCategoryRenderer0.getLegendItems()
minMaxCategoryRenderer1 = MinMaxCategoryRenderer()
statisticalLineAndShapeRenderer0 = StatisticalLineAndShapeRenderer()
categoryPlot0 = CategoryPlot()
minMaxCategoryRenderer2 = MinMaxCategoryRenderer()
minMaxCategoryRenderer2.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
minMaxCategoryRenderer2.getLegendItems()

# Test 8251
# --- translated method: test8251 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
minMaxCategoryRenderer1 = MinMaxCategoryRenderer()
categoryPlot0 = CategoryPlot()
minMaxCategoryRenderer1.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
minMaxCategoryRenderer1.getLegendItems()

# Test 8558
# --- translated method: test8558 ---
minMaxCategoryRenderer0 = MinMaxCategoryRenderer()
categoryPlot0 = CategoryPlot()
minMaxCategoryRenderer0.setPlot(categoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
minMaxCategoryRenderer0.getLegendItems()

# Test 2082
# --- translated method: test2082 ---
statisticalBarRenderer0 = StatisticalBarRenderer()
objectArray0 = JArray(JClass("java.lang.Object"))(1)[1]
legendItemCollection0 = statisticalBarRenderer0.getLegendItems()
objectArray1 = JArray(JClass("java.lang.Object"))(8)
defaultCategoryItemRenderer0 = DefaultCategoryItemRenderer()
object0 = defaultCategoryItemRenderer0.clone()
categorySeriesLabelGenerator0 = statisticalBarRenderer0.getLegendItemLabelGenerator()
defaultCategoryItemRenderer0.setLegendItemToolTipGenerator(categorySeriesLabelGenerator0)
cyclicNumberAxis0 = CyclicNumberAxis((-3462.345870784), "{0}")
cyclicNumberAxis0.setLabelPaint((JObject(object0, JClass("org.jfree.chart.renderer.AbstractRenderer"))).DEFAULT_OUTLINE_PAINT)
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot(cyclicNumberAxis0)
statisticalBarRenderer0.setPlot(combinedRangeCategoryPlot0)
defaultCategoryItemRenderer0.setSeriesShapesFilled(1160, False)
objectArray1[0] = object0
objectArray1[1] = JObject(statisticalBarRenderer0, JClass("java.lang.Object"))
objectArray1[3] = JObject(statisticalBarRenderer0, JClass("java.lang.Object"))
objectArray1[4] = JObject(statisticalBarRenderer0, JClass("java.lang.Object"))
objectArray1[5] = JObject(statisticalBarRenderer0, JClass("java.lang.Object"))
objectArray1[6] = JObject(statisticalBarRenderer0, JClass("java.lang.Object"))
defaultCategoryItemRenderer0.setAutoPopulateSeriesOutlineStroke(True)
objectArray1[7] = JObject(statisticalBarRenderer0, JClass("java.lang.Object"))
objectArray0[0] = objectArray1
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalBarRenderer0.getLegendItems()

# Test 14890
# --- translated method: test14890 ---
statisticalBarRenderer0 = StatisticalBarRenderer()
combinedRangeCategoryPlot0 = CombinedRangeCategoryPlot()
statisticalBarRenderer0.setPlot(combinedRangeCategoryPlot0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
statisticalBarRenderer0.getLegendItems()

# Test 13944
# --- translated method: test13944 ---
stackedBarRenderer3D0 = StackedBarRenderer3D((-775.0), (-775.0))
categoryAxis3D0 = CategoryAxis3D()
categoryAxis3D0.setTickLabelFont(JObject(stackedBarRenderer3D0.ZERO, JClass("java.lang.Comparable")), stackedBarRenderer3D0.DEFAULT_VALUE_LABEL_FONT)
logAxis0 = LogAxis()
categoryPlot0 = CategoryPlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")), categoryAxis3D0, logAxis0, stackedBarRenderer3D0)
paint0 = categoryPlot0.getBackgroundPaint()
stackedBarRenderer3D0.setLegendTextPaint(81, paint0)
# Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
# [Defects4J_BugReport_Violation]
stackedBarRenderer3D0.getLegendItems()
