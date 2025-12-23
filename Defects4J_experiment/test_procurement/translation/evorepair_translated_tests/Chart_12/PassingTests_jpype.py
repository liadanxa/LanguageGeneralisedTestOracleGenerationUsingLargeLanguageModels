# Auto-generated JPype lines translated from Java test
import jpype, jpype.imports
from jpype import JClass, JObject, JArray
from jpype.types import JInt, JLong, JDouble, JFloat, JShort, JByte, JBoolean

# Source: D:\Masterthesis\evorepair_extracted_tests_out\Chart_12\PassingTests.java

from java.awt import BasicStroke
from java.awt import CheckboxMenuItem
from java.awt import Choice
from java.awt import Color
from java.awt import Component
from java.awt import ComponentOrientation
from java.awt import Dimension
from java.awt import Font
from java.awt import Graphics
from java.awt import Graphics2D
from java.awt import Image
from java.awt import Label
from java.awt import Paint
from java.awt import Point
from java.awt import Polygon
from java.awt import Rectangle
from java.awt import RenderingHints
from java.awt import ScrollPane
from java.awt import Shape
from java.awt import Stroke
from java.awt import SystemColor
from java.awt.color import ColorSpace
from java.awt.color import ICC_Profile
from java.awt.font import FontRenderContext
from java.awt.geom import AffineTransform
from java.awt.geom import Line2D
from java.awt.geom import Point2D
from java.awt.geom import Rectangle2D
from java.awt.image import AffineTransformOp
from java.awt.image import BufferedImage
from java.awt.image import ByteLookupTable
from java.awt.image import ColorConvertOp
from java.awt.image import ConvolveOp
from java.awt.image import DataBuffer
from java.awt.image import DataBufferInt
from java.awt.image import DataBufferShort
from java.awt.image import DirectColorModel
from java.awt.image import IndexColorModel
from java.awt.image import Kernel
from java.awt.image import LookupOp
from java.awt.image import LookupTable
from java.awt.image import MultiPixelPackedSampleModel
from java.awt.image import Raster
from java.awt.image import RescaleOp
from java.awt.image import ShortLookupTable
from java.io import File
from java.io import PipedInputStream
from java.io import PipedOutputStream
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
from java.lang.reflect import Array
from java.math import BigInteger
from java.net import URL
from java.sql import Connection
from java.text import AttributedCharacterIterator
from java.text import DateFormat
from java.text import DecimalFormat
from java.text import NumberFormat
from java.text import ParsePosition
from java.text import SimpleDateFormat
from java.time import Clock
from java.time import Duration
from java.time import Instant
from java.time import LocalDate
from java.time import ZoneId
from java.time import ZonedDateTime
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
from java.util import Vector
from java.util.concurrent import ExecutorService
from java.util.concurrent import Executors
from java.util.concurrent import Future
from java.util.concurrent import TimeUnit
from javax.accessibility import AccessibleContext
from javax.swing import DefaultComboBoxModel
from javax.swing import DefaultListCellRenderer
from javax.swing import JApplet
from javax.swing import JColorChooser
from javax.swing import JComboBox
from javax.swing import JEditorPane
from javax.swing import JFormattedTextField
from javax.swing import JFrame
from javax.swing import JLayeredPane
from javax.swing import JList
from javax.swing import JOptionPane
from javax.swing import JPasswordField
from javax.swing import JPopupMenu
from javax.swing import JScrollPane
from javax.swing import JSpinner
from javax.swing import JTabbedPane
from javax.swing import JTable
from javax.swing import JTextArea
from javax.swing import JTextPane
from javax.swing import JToolBar
from javax.swing import JToolTip
from javax.swing import JTree
from javax.swing import TransferHandler
from javax.swing.border import AbstractBorder
from javax.swing.border import Border
from javax.swing.border import SoftBevelBorder
from javax.swing.plaf.basic import BasicTreeUI
from javax.swing.plaf.metal import MetalTabbedPaneUI
from javax.swing.plaf.metal import MetalTreeUI
from javax.swing.plaf.multi import MultiListUI
from javax.swing.plaf.multi import MultiTabbedPaneUI
from javax.swing.plaf.multi import MultiTextUI
from javax.swing.plaf.synth import SynthFormattedTextFieldUI
from javax.swing.plaf.synth import SynthTreeUI
from javax.swing.text import AttributeSet
from javax.swing.text import DefaultCaret
from javax.swing.text import DefaultStyledDocument
from javax.swing.text import Element
from javax.swing.text import GapContent
from javax.swing.text import GlyphView
from javax.swing.text import JTextComponent
from javax.swing.text import LabelView
from javax.swing.text import Position
from javax.swing.text import Segment
from javax.swing.text import SimpleAttributeSet
from javax.swing.text import Style
from javax.swing.text import StyleContext
from javax.swing.text import StyledEditorKit
from javax.swing.tree import DefaultTreeCellRenderer
from javax.swing.undo import StateEdit
from javax.swing.undo import StateEditable
from javax.swing.undo import UndoManager
from javax.swing.undo import UndoableEdit
from org.jfree.chart import ChartPanel
from org.jfree.chart import ChartRenderingInfo
from org.jfree.chart import JFreeChart
from org.jfree.chart import LegendItemCollection
from org.jfree.chart import PolarChartPanel
from org.jfree.chart.annotations import CategoryPointerAnnotation
from org.jfree.chart.annotations import XYShapeAnnotation
from org.jfree.chart.axis import Axis
from org.jfree.chart.axis import AxisLocation
from org.jfree.chart.axis import CategoryAxis
from org.jfree.chart.axis import CategoryAxis3D
from org.jfree.chart.axis import CyclicNumberAxis
from org.jfree.chart.axis import DateAxis
from org.jfree.chart.axis import DateTickUnit
from org.jfree.chart.axis import ExtendedCategoryAxis
from org.jfree.chart.axis import LogAxis
from org.jfree.chart.axis import LogarithmicAxis
from org.jfree.chart.axis import PeriodAxisLabelInfo
from org.jfree.chart.axis import SegmentedTimeline
from org.jfree.chart.axis import StandardTickUnitSource
from org.jfree.chart.axis import SubCategoryAxis
from org.jfree.chart.axis import SymbolAxis
from org.jfree.chart.axis import TickUnit
from org.jfree.chart.axis import TickUnits
from org.jfree.chart.axis import ValueAxis
from org.jfree.chart.block import BlockContainer
from org.jfree.chart.block import FlowArrangement
from org.jfree.chart.block import LabelBlock
from org.jfree.chart.entity import ChartEntity
from org.jfree.chart.entity import EntityCollection
from org.jfree.chart.entity import StandardEntityCollection
from org.jfree.chart.event import AxisChangeEvent
from org.jfree.chart.event import ChartChangeEventType
from org.jfree.chart.event import MarkerChangeEvent
from org.jfree.chart.event import PlotChangeEvent
from org.jfree.chart.event import TitleChangeEvent
from org.jfree.chart.labels import CategorySeriesLabelGenerator
from org.jfree.chart.plot import CategoryMarker
from org.jfree.chart.plot import CategoryPlot
from org.jfree.chart.plot import CombinedDomainCategoryPlot
from org.jfree.chart.plot import CombinedRangeCategoryPlot
from org.jfree.chart.plot import CombinedRangeXYPlot
from org.jfree.chart.plot import CompassPlot
from org.jfree.chart.plot import CrosshairState
from org.jfree.chart.plot import DefaultDrawingSupplier
from org.jfree.chart.plot import DrawingSupplier
from org.jfree.chart.plot import IntervalMarker
from org.jfree.chart.plot import MeterPlot
from org.jfree.chart.plot import MultiplePiePlot
from org.jfree.chart.plot import PieLabelDistributor
from org.jfree.chart.plot import PiePlot
from org.jfree.chart.plot import PiePlot3D
from org.jfree.chart.plot import PiePlotState
from org.jfree.chart.plot import Plot
from org.jfree.chart.plot import PlotOrientation
from org.jfree.chart.plot import PlotRenderingInfo
from org.jfree.chart.plot import PlotState
from org.jfree.chart.plot import PolarPlot
from org.jfree.chart.plot import RingPlot
from org.jfree.chart.plot import SpiderWebPlot
from org.jfree.chart.plot import ThermometerPlot
from org.jfree.chart.plot import ValueMarker
from org.jfree.chart.plot import WaferMapPlot
from org.jfree.chart.plot import XYPlot
from org.jfree.chart.renderer import AbstractRenderer
from org.jfree.chart.renderer import DefaultPolarItemRenderer
from org.jfree.chart.renderer import WaferMapRenderer
from org.jfree.chart.renderer.category import StatisticalBarRenderer
from org.jfree.chart.renderer.category import WaterfallBarRenderer
from org.jfree.chart.renderer.xy import StandardXYItemRenderer
from org.jfree.chart.renderer.xy import XYBarRenderer
from org.jfree.chart.renderer.xy import XYBlockRenderer
from org.jfree.chart.renderer.xy import XYBoxAndWhiskerRenderer
from org.jfree.chart.renderer.xy import XYDotRenderer
from org.jfree.chart.text import TextFragment
from org.jfree.chart.title import CompositeTitle
from org.jfree.chart.title import LegendTitle
from org.jfree.chart.title import TextTitle
from org.jfree.chart.title import Title
from org.jfree.chart.util import RectangleAnchor
from org.jfree.chart.util import RectangleEdge
from org.jfree.chart.util import RectangleInsets
from org.jfree.chart.util import StandardGradientPaintTransformer
from org.jfree.chart.util import TableOrder
from org.jfree.data.category import CategoryDataset
from org.jfree.data.category import DefaultCategoryDataset
from org.jfree.data.category import DefaultIntervalCategoryDataset
from org.jfree.data.gantt import TaskSeriesCollection
from org.jfree.data.general import CombinedDataset
from org.jfree.data.general import DatasetChangeEvent
from org.jfree.data.general import DatasetChangeListener
from org.jfree.data.general import DatasetGroup
from org.jfree.data.general import DefaultKeyedValues2DDataset
from org.jfree.data.general import DefaultPieDataset
from org.jfree.data.general import DefaultValueDataset
from org.jfree.data.general import SeriesChangeEvent
from org.jfree.data.general import SeriesDataset
from org.jfree.data.general import WaferMapDataset
from org.jfree.data.jdbc import JDBCCategoryDataset
from org.jfree.data.jdbc import JDBCPieDataset
from org.jfree.data.jdbc import JDBCXYDataset
from org.jfree.data.statistics import DefaultBoxAndWhiskerCategoryDataset
from org.jfree.data.statistics import DefaultMultiValueCategoryDataset
from org.jfree.data.statistics import DefaultStatisticalCategoryDataset
from org.jfree.data.time import Day
from org.jfree.data.time import DynamicTimeSeriesCollection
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
from org.jfree.data.time import TimePeriodValues
from org.jfree.data.time import TimePeriodValuesCollection
from org.jfree.data.time import TimeSeries
from org.jfree.data.time import TimeSeriesDataItem
from org.jfree.data.time import Week
from org.jfree.data.time import Year
from org.jfree.data.xy import CategoryTableXYDataset
from org.jfree.data.xy import DefaultTableXYDataset
from org.jfree.data.xy import DefaultWindDataset
from org.jfree.data.xy import DefaultXYDataset
from org.jfree.data.xy import OHLCDataItem
from org.jfree.data.xy import VectorSeriesCollection
from org.jfree.data.xy import XYDataItem
from org.jfree.data.xy import XYDataset
from org.jfree.data.xy import XYDatasetTableModel
from org.jfree.data.xy import XYIntervalSeries
from org.jfree.data.xy import XYSeries
from org.jfree.data.xy import YIntervalSeriesCollection
from org.junit import After
from org.junit import Before
from org.junit import Test
from org.junit.runner import RunWith
from sun.awt import SunHints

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

# Test 29364
# --- translated method: test29364 ---
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultStatisticalCategoryDataset0)

# Test 29390
# --- translated method: test29390 ---
defaultBoxAndWhiskerCategoryDataset0 = DefaultBoxAndWhiskerCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultBoxAndWhiskerCategoryDataset0)

# Test 29392
# --- translated method: test29392 ---
taskSeriesCollection0 = TaskSeriesCollection()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(taskSeriesCollection0)

# Test 29694
# --- translated method: test29694 ---
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultMultiValueCategoryDataset0)

# Test 29697
# --- translated method: test29697 ---
defaultKeyedValues2DDataset0 = DefaultKeyedValues2DDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultKeyedValues2DDataset0)

# Test 29680
# --- translated method: test29680 ---
defaultCategoryDataset0 = DefaultCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultCategoryDataset0)

# Test 90
# --- translated method: test90 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 8
# --- translated method: test8 ---
multiplePiePlot0 = MultiplePiePlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")))

# Test 2
# --- translated method: test2 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 43238
# --- translated method: test43238 ---
defaultCategoryDataset0 = DefaultCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultCategoryDataset0)

# Test 43247
# --- translated method: test43247 ---
taskSeriesCollection0 = TaskSeriesCollection()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(taskSeriesCollection0)

# Test 43552
# --- translated method: test43552 ---
defaultBoxAndWhiskerCategoryDataset0 = DefaultBoxAndWhiskerCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultBoxAndWhiskerCategoryDataset0)

# Test 44467
# --- translated method: test44467 ---
defaultKeyedValues2DDataset0 = DefaultKeyedValues2DDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultKeyedValues2DDataset0)

# Test 44784
# --- translated method: test44784 ---
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultMultiValueCategoryDataset0)

# Test 45535
# --- translated method: test45535 ---
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultStatisticalCategoryDataset0)

# Test 3443
# --- translated method: test3443 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 60
# --- translated method: test60 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 4
# --- translated method: test4 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 44052
# --- translated method: test44052 ---
taskSeriesCollection0 = TaskSeriesCollection()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(taskSeriesCollection0)

# Test 44278
# --- translated method: test44278 ---
defaultCategoryDataset0 = DefaultCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultCategoryDataset0)

# Test 44371
# --- translated method: test44371 ---
defaultKeyedValues2DDataset0 = DefaultKeyedValues2DDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultKeyedValues2DDataset0)

# Test 44621
# --- translated method: test44621 ---
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultStatisticalCategoryDataset0)

# Test 47327
# --- translated method: test47327 ---
defaultBoxAndWhiskerCategoryDataset0 = DefaultBoxAndWhiskerCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultBoxAndWhiskerCategoryDataset0)

# Test 47470
# --- translated method: test47470 ---
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultMultiValueCategoryDataset0)

# Test 4
# --- translated method: test4_dup1 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 36752
# --- translated method: test36752 ---
taskSeriesCollection0 = TaskSeriesCollection()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(taskSeriesCollection0)

# Test 37110
# --- translated method: test37110 ---
defaultKeyedValues2DDataset0 = DefaultKeyedValues2DDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultKeyedValues2DDataset0)

# Test 37723
# --- translated method: test37723 ---
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultStatisticalCategoryDataset0)

# Test 37736
# --- translated method: test37736 ---
defaultCategoryDataset0 = DefaultCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultCategoryDataset0)

# Test 40103
# --- translated method: test40103 ---
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultMultiValueCategoryDataset0)

# Test 30
# --- translated method: test30 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 2
# --- translated method: test2_dup1 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 43186
# --- translated method: test43186 ---
taskSeriesCollection0 = TaskSeriesCollection()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(taskSeriesCollection0)

# Test 44145
# --- translated method: test44145 ---
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultStatisticalCategoryDataset0)

# Test 44484
# --- translated method: test44484 ---
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultMultiValueCategoryDataset0)

# Test 44873
# --- translated method: test44873 ---
defaultKeyedValues2DDataset0 = DefaultKeyedValues2DDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultKeyedValues2DDataset0)

# Test 689
# --- translated method: test689 ---
taskSeriesCollection0 = TaskSeriesCollection()
multiplePiePlot0 = MultiplePiePlot()

# Test 34
# --- translated method: test34 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 4
# --- translated method: test4_dup2 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 29757
# --- translated method: test29757 ---
defaultBoxAndWhiskerCategoryDataset0 = DefaultBoxAndWhiskerCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultBoxAndWhiskerCategoryDataset0)

# Test 29774
# --- translated method: test29774 ---
defaultKeyedValues2DDataset0 = DefaultKeyedValues2DDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultKeyedValues2DDataset0)

# Test 30051
# --- translated method: test30051 ---
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultMultiValueCategoryDataset0)

# Test 30758
# --- translated method: test30758 ---
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultStatisticalCategoryDataset0)

# Test 6
# --- translated method: test6 ---
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
xYBoxAndWhiskerRenderer0 = XYBoxAndWhiskerRenderer(0.0)
paint0 = xYBoxAndWhiskerRenderer0.getBoxPaint()
waterfallBarRenderer0 = WaterfallBarRenderer(paint0, xYBoxAndWhiskerRenderer0.DEFAULT_PAINT, xYBoxAndWhiskerRenderer0.DEFAULT_PAINT, xYBoxAndWhiskerRenderer0.DEFAULT_PAINT)
categoryPlot0 = waterfallBarRenderer0.getPlot()
defaultMultiValueCategoryDataset0.removeChangeListener(JObject(None, JClass("org.jfree.data.general.DatasetChangeListener")))
object0 = defaultMultiValueCategoryDataset0.clone()
datasetGroup0 = DatasetGroup("FL<3h+/!wm6/S6pi8")
defaultMultiValueCategoryDataset0.setGroup(datasetGroup0)
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultMultiValueCategoryDataset0)

# Test 33627
# --- translated method: test33627 ---
defaultCategoryDataset0 = DefaultCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultCategoryDataset0)

# Test 33612
# --- translated method: test33612 ---
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultMultiValueCategoryDataset0)

# Test 33599
# --- translated method: test33599 ---
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultStatisticalCategoryDataset0)

# Test 33920
# --- translated method: test33920 ---
taskSeriesCollection0 = TaskSeriesCollection()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(taskSeriesCollection0)

# Test 33921
# --- translated method: test33921 ---
defaultBoxAndWhiskerCategoryDataset0 = DefaultBoxAndWhiskerCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultBoxAndWhiskerCategoryDataset0)

# Test 35648
# --- translated method: test35648 ---
defaultKeyedValues2DDataset0 = DefaultKeyedValues2DDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultKeyedValues2DDataset0)

# Test 3833
# --- translated method: test3833 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 24
# --- translated method: test24 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 2
# --- translated method: test2_dup2 ---
categoryDataset0 = None
multiplePiePlot0 = MultiplePiePlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")))

# Test 12038
# --- translated method: test12038 ---
defaultBoxAndWhiskerCategoryDataset0 = DefaultBoxAndWhiskerCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultBoxAndWhiskerCategoryDataset0)

# Test 12366
# --- translated method: test12366 ---
taskSeriesCollection0 = TaskSeriesCollection()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(taskSeriesCollection0)

# Test 12597
# --- translated method: test12597 ---
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultStatisticalCategoryDataset0)

# Test 13032
# --- translated method: test13032 ---
defaultCategoryDataset0 = DefaultCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultCategoryDataset0)

# Test 2654
# --- translated method: test2654 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 428
# --- translated method: test428 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 38
# --- translated method: test38 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 2
# --- translated method: test2_dup3 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 44389
# --- translated method: test44389 ---
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultStatisticalCategoryDataset0)

# Test 44736
# --- translated method: test44736 ---
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultMultiValueCategoryDataset0)

# Test 44737
# --- translated method: test44737 ---
taskSeriesCollection0 = TaskSeriesCollection()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(taskSeriesCollection0)

# Test 46029
# --- translated method: test46029 ---
defaultBoxAndWhiskerCategoryDataset0 = DefaultBoxAndWhiskerCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultBoxAndWhiskerCategoryDataset0)

# Test 46
# --- translated method: test46 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 2
# --- translated method: test2_dup4 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 40641
# --- translated method: test40641 ---
defaultKeyedValues2DDataset0 = DefaultKeyedValues2DDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultKeyedValues2DDataset0)

# Test 40664
# --- translated method: test40664 ---
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultMultiValueCategoryDataset0)

# Test 40734
# --- translated method: test40734 ---
defaultCategoryDataset0 = DefaultCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultCategoryDataset0)

# Test 41058
# --- translated method: test41058 ---
defaultBoxAndWhiskerCategoryDataset0 = DefaultBoxAndWhiskerCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultBoxAndWhiskerCategoryDataset0)

# Test 41350
# --- translated method: test41350 ---
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultStatisticalCategoryDataset0)

# Test 36659
# --- translated method: test36659 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 38
# --- translated method: test38_dup1 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 47495
# --- translated method: test47495 ---
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultMultiValueCategoryDataset0)

# Test 47477
# --- translated method: test47477 ---
defaultKeyedValues2DDataset0 = DefaultKeyedValues2DDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultKeyedValues2DDataset0)

# Test 43198
# --- translated method: test43198 ---
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultStatisticalCategoryDataset0)

# Test 43522
# --- translated method: test43522 ---
defaultCategoryDataset0 = DefaultCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultCategoryDataset0)

# Test 45461
# --- translated method: test45461 ---
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
stack0 = Stack()
multiplePiePlot0 = MultiplePiePlot()

# Test 641
# --- translated method: test641 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 50
# --- translated method: test50 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 6
# --- translated method: test6_dup1 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 42726
# --- translated method: test42726 ---
defaultCategoryDataset0 = DefaultCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultCategoryDataset0)

# Test 42762
# --- translated method: test42762 ---
defaultKeyedValues2DDataset0 = DefaultKeyedValues2DDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultKeyedValues2DDataset0)

# Test 43066
# --- translated method: test43066 ---
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultStatisticalCategoryDataset0)

# Test 43377
# --- translated method: test43377 ---
taskSeriesCollection0 = TaskSeriesCollection()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(taskSeriesCollection0)

# Test 43727
# --- translated method: test43727 ---
defaultBoxAndWhiskerCategoryDataset0 = DefaultBoxAndWhiskerCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultBoxAndWhiskerCategoryDataset0)

# Test 24222
# --- translated method: test24222 ---
defaultBoxAndWhiskerCategoryDataset0 = DefaultBoxAndWhiskerCategoryDataset()
multiplePiePlot0 = MultiplePiePlot()

# Test 210
# --- translated method: test210 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 86
# --- translated method: test86 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 28
# --- translated method: test28 ---
defaultCategoryDataset0 = DefaultCategoryDataset()
list0 = defaultCategoryDataset0.getRowKeys()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultCategoryDataset0)

# Test 2
# --- translated method: test2_dup5 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 37856
# --- translated method: test37856 ---
defaultMultiValueCategoryDataset0 = DefaultMultiValueCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultMultiValueCategoryDataset0)

# Test 37912
# --- translated method: test37912 ---
defaultStatisticalCategoryDataset0 = DefaultStatisticalCategoryDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultStatisticalCategoryDataset0)

# Test 38236
# --- translated method: test38236 ---
taskSeriesCollection0 = TaskSeriesCollection()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(taskSeriesCollection0)

# Test 38226
# --- translated method: test38226 ---
defaultKeyedValues2DDataset0 = DefaultKeyedValues2DDataset()
multiplePiePlot0 = None
multiplePiePlot0 = MultiplePiePlot(defaultKeyedValues2DDataset0)

# Test 21161
# --- translated method: test21161 ---
multiplePiePlot0 = MultiplePiePlot(JObject(None, JClass("org.jfree.data.category.CategoryDataset")))

# Test 80
# --- translated method: test80 ---
multiplePiePlot0 = MultiplePiePlot()
tableOrder0 = TableOrder.BY_COLUMN
multiplePiePlot0.setDataExtractOrder(tableOrder0)
defaultKeyedValues2DDataset0 = DefaultKeyedValues2DDataset()
defaultKeyedValues2DDataset0.validateObject()
multiplePiePlot0.setDataset(defaultKeyedValues2DDataset0)
categoryDataset0 = multiplePiePlot0.getDataset()
multiplePiePlot1 = MultiplePiePlot(defaultKeyedValues2DDataset0)

# Test 70
# --- translated method: test70 ---
multiplePiePlot0 = MultiplePiePlot()

# Test 2
# --- translated method: test2_dup6 ---
multiplePiePlot0 = MultiplePiePlot()
