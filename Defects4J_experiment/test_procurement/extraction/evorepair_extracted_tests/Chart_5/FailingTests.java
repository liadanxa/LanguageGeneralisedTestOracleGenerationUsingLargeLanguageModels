// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.beans.PropertyChangeListener;
import java.lang.System;
import java.math.BigInteger;
import java.text.ChoiceFormat;
import java.text.DateFormatSymbols;
import java.time.Clock;
import java.time.Instant;
import java.time.ZoneOffset;
import java.time.ZonedDateTime;
import java.time.chrono.ChronoLocalDate;
import java.time.chrono.HijrahDate;
import java.time.chrono.MinguoDate;
import java.time.temporal.ChronoUnit;
import java.util.ArrayList;
import java.util.Calendar;
import java.util.Date;
import java.util.LinkedList;
import java.util.List;
import java.util.Locale;
import java.util.Set;
import java.util.SimpleTimeZone;
import java.util.Stack;
import java.util.TimeZone;
import javax.swing.JButton;
import javax.swing.JLayer;
import javax.swing.JLayeredPane;
import javax.swing.JToolBar;
import javax.swing.JToolTip;
import javax.swing.plaf.LayerUI;
import javax.swing.plaf.basic.BasicLabelUI;
import javax.swing.plaf.synth.SynthLabelUI;
import javax.swing.plaf.synth.SynthRadioButtonMenuItemUI;
import javax.swing.plaf.synth.SynthSplitPaneUI;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.evosuite.runtime.mock.java.text.MockSimpleDateFormat;
import org.evosuite.runtime.mock.java.time.MockClock;
import org.evosuite.runtime.mock.java.time.MockInstant;
import org.evosuite.runtime.mock.java.time.MockLocalDate;
import org.evosuite.runtime.mock.java.time.chrono.MockHijrahDate;
import org.evosuite.runtime.mock.java.time.chrono.MockMinguoDate;
import org.evosuite.runtime.mock.java.util.MockCalendar;
import org.evosuite.runtime.mock.java.util.MockDate;
import org.evosuite.runtime.mock.java.util.MockGregorianCalendar;
import org.evosuite.runtime.testdata.EvoSuiteFile;
import org.evosuite.runtime.testdata.FileSystemHandling;
import org.jfree.data.gantt.TaskSeriesCollection;
import org.jfree.data.gantt.XYTaskDataset;
import org.jfree.data.general.CombinedDataset;
import org.jfree.data.general.SeriesChangeListener;
import org.jfree.data.general.SeriesDataset;
import org.jfree.data.statistics.DefaultBoxAndWhiskerCategoryDataset;
import org.jfree.data.statistics.DefaultBoxAndWhiskerXYDataset;
import org.jfree.data.statistics.SimpleHistogramBin;
import org.jfree.data.statistics.SimpleHistogramDataset;
import org.jfree.data.time.Day;
import org.jfree.data.time.FixedMillisecond;
import org.jfree.data.time.Hour;
import org.jfree.data.time.Millisecond;
import org.jfree.data.time.Minute;
import org.jfree.data.time.Month;
import org.jfree.data.time.Quarter;
import org.jfree.data.time.RegularTimePeriod;
import org.jfree.data.time.Second;
import org.jfree.data.time.SerialDate;
import org.jfree.data.time.SimpleTimePeriod;
import org.jfree.data.time.SpreadsheetDate;
import org.jfree.data.time.TimeSeries;
import org.jfree.data.time.TimeSeriesDataItem;
import org.jfree.data.time.Week;
import org.jfree.data.time.Year;
import org.jfree.data.xy.CategoryTableXYDataset;
import org.jfree.data.xy.DefaultOHLCDataset;
import org.jfree.data.xy.DefaultTableXYDataset;
import org.jfree.data.xy.DefaultWindDataset;
import org.jfree.data.xy.DefaultXYDataset;
import org.jfree.data.xy.MatrixSeries;
import org.jfree.data.xy.OHLCDataItem;
import org.jfree.data.xy.XYBarDataset;
import org.jfree.data.xy.XYDataItem;
import org.jfree.data.xy.XYDatasetTableModel;
import org.jfree.data.xy.XYSeries;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class FailingTests {

public void test3536()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      ArrayList<Object> arrayList0 = new ArrayList<Object>();
      xYSeries0.data = (List) arrayList0;
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      xYSeries0.add((-694.86602785), (double) 4L, false);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-694.86602785), 0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2430()  throws Throwable  {
    try {
      Week week0 = new Week();
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar();
      XYSeries xYSeries0 = new XYSeries(mockGregorianCalendar0);
      Double double0 = new Double(1379.92335);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) 1, (Number) double0);
      Date date0 = mockGregorianCalendar0.getGregorianChange();
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(date0, date0);
      Object object0 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      MockDate mockDate0 = new MockDate(1, 1, 1, 1, 1, 53);
      xYSeries0.add(0.0, (Number) 1, false);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, 894.28765);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3549()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Float float0 = new Float(0.0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) float0, (Number) float0);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Date date0 = simpleTimePeriod0.getEnd();
      List list0 = xYSeries0.getItems();
      Integer integer1 = JLayeredPane.POPUP_LAYER;
      xYSeries0.add((Number) integer1, (Number) integer0);
      xYSeries0.add(0.5, (Number) integer0, true);
      xYSeries0.fireSeriesChanged();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, 0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3086()  throws Throwable  {
    try {
      Month month0 = new Month();
      XYSeries xYSeries0 = new XYSeries(month0);
      Stack<XYDataItem> stack0 = new Stack<XYDataItem>();
      xYSeries0.data = (List) stack0;
      Integer integer0 = JLayeredPane.POPUP_LAYER;
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer0);
      boolean boolean0 = stack0.add((XYDataItem) null);
      xYSeries0.add(0.0, (Number) integer0, true);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, 1.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1613()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(1617.87, 1617.87);
      Integer integer0 = JLayeredPane.POPUP_LAYER;
      xYSeries0.add((double) 4L, (Number) null, true);
      Date date0 = simpleTimePeriod0.getEnd();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((double) 4L, 2118.1264291322136);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2914()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Float float0 = new Float(0.0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) float0, (Number) float0);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Integer integer1 = JLayeredPane.POPUP_LAYER;
      xYSeries0.add((Number) integer1, (Number) integer0);
      xYSeries0.add(0.5, (Number) integer0, true);
      Date date0 = simpleTimePeriod0.getStart();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, 1589.77);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2168()  throws Throwable  {
    try {
      Month month0 = new Month();
      XYSeries xYSeries0 = new XYSeries(month0);
      Stack<XYDataItem> stack0 = new Stack<XYDataItem>();
      Integer integer0 = JLayeredPane.POPUP_LAYER;
      xYSeries0.add((-1.0), (Number) integer0, true);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-1.0), Double.NEGATIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3700()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((double) 4L, (double) 4L);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1963()  throws Throwable  {
    try {
      Week week0 = new Week();
      XYSeries xYSeries0 = new XYSeries(week0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Integer integer1 = JLayeredPane.POPUP_LAYER;
      Object object0 = new Object();
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(53, 2299L);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) integer0, (Number) 1);
      boolean boolean0 = simpleTimePeriod0.equals((Object) null);
      Date date0 = simpleTimePeriod0.getStart();
      xYSeries0.add((double) 1, (Number) 1, false);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((double) 1, 0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1608()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-1.0), (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test259()  throws Throwable  {
    try {
      Month month0 = new Month();
      XYSeries xYSeries0 = new XYSeries(month0);
      Stack<XYDataItem> stack0 = new Stack<XYDataItem>();
      xYSeries0.data = (List) stack0;
      Integer integer0 = JLayeredPane.POPUP_LAYER;
      xYSeries0.add(0.0, (Number) integer0, true);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, 1.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10880()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      List list0 = xYSeries0.getItems();
      xYSeries0.add(0.0, (Number) integer0);
      Object object0 = xYSeries0.clone();
      xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, false);
      int int0 = xYSeries0.getItemCount();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10573()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      int int0 = xYSeries0.getItemCount();
      Integer integer1 = JLayeredPane.POPUP_LAYER;
      xYSeries0.add(Double.POSITIVE_INFINITY, (Number) integer1);
      Number number0 = xYSeries0.getX(0);
      xYSeries0.add(0.0, number0);
      xYSeries0.add((-1849.31337140854), Double.POSITIVE_INFINITY, false);
      int int1 = xYSeries0.getItemCount();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-1849.31337140854), (double) 3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10179()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add(0.0, (Number) integer0);
      xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, false);
      int int0 = xYSeries0.getItemCount();
      Integer integer1 = JLayeredPane.POPUP_LAYER;
      xYSeries0.add(Double.POSITIVE_INFINITY, (Number) integer1);
      Number number0 = xYSeries0.getX(2);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      DefaultBoxAndWhiskerXYDataset defaultBoxAndWhiskerXYDataset0 = new DefaultBoxAndWhiskerXYDataset(integer0);
      xYSeries1.addChangeListener(defaultBoxAndWhiskerXYDataset0);
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9995()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      List list0 = xYSeries0.getItems();
      xYSeries0.add(0.0, (Number) integer0);
      xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, false);
      int int0 = xYSeries0.getItemCount();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, (-0.0432853856821539));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8773()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.POPUP_LAYER;
      xYSeries0.add(0.0, (Number) integer0);
      Date date0 = simpleTimePeriod0.getEnd();
      xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, false);
      Date date1 = simpleTimePeriod0.getStart();
      int int0 = xYSeries0.getItemCount();
      Integer integer1 = JLayeredPane.POPUP_LAYER;
      xYSeries0.add(Double.POSITIVE_INFINITY, (Number) integer1);
      Number number0 = xYSeries0.getX(2);
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, (double) 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8470()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add(0.0, (Number) integer0);
      xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, false);
      int int0 = xYSeries0.getItemCount();
      Integer integer1 = JLayeredPane.POPUP_LAYER;
      Object object0 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8466()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      List list0 = xYSeries0.getItems();
      xYSeries0.add(0.0, (Number) integer0);
      xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, false);
      int int0 = xYSeries0.getItemCount();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7985()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add(0.0, (Number) integer0);
      xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, false);
      int int0 = xYSeries0.getItemCount();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7841()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.POPUP_LAYER;
      xYSeries0.add(0.0, (Number) integer0);
      Date date0 = simpleTimePeriod0.getEnd();
      xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, false);
      int int0 = xYSeries0.getItemCount();
      Integer integer1 = JLayeredPane.POPUP_LAYER;
      xYSeries0.add(Double.POSITIVE_INFINITY, (Number) integer1);
      Number number0 = xYSeries0.getX(2);
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, (double) 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4627()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add(0.0, (Number) integer0);
      xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, false);
      int int0 = xYSeries0.getItemCount();
      Integer integer1 = JLayeredPane.POPUP_LAYER;
      xYSeries0.add(Double.POSITIVE_INFINITY, (Number) integer1);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11317()  throws Throwable  {
    try {
      Millisecond millisecond0 = new Millisecond();
      XYSeries xYSeries0 = new XYSeries(millisecond0);
      xYSeries0.add((double) 999, (-1162.6887), true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add((double) 1, (Number) 999);
      Number number0 = xYSeries0.getX(1);
      Object object0 = xYSeries0.clone();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1162.6887), (double) 1);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((double) 0, 1.7976931348623157E308);
      int int1 = xYSeries0.hashCode();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, 0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8715()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add(0.0, (Number) integer0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-684.969308), 0.0);
      xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, false);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(Double.POSITIVE_INFINITY, (Number) integer0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, Double.POSITIVE_INFINITY);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7905()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add(0.0, (Number) integer0);
      xYSeries0.add(Double.POSITIVE_INFINITY, 0.0, false);
      Object object0 = new Object();
      Object object1 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object1);
      List list0 = xYSeries0.getItems();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(Double.POSITIVE_INFINITY, 1.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10592()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(number0, (Number) integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9784()  throws Throwable  {
    try {
      Millisecond millisecond0 = new Millisecond();
      XYSeries xYSeries0 = new XYSeries(millisecond0);
      xYSeries0.add((double) 0, (double) 999, true);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, (double) 999);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2749()  throws Throwable  {
    try {
      Millisecond millisecond0 = new Millisecond();
      XYSeries xYSeries0 = new XYSeries(millisecond0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(0.0, (double) 999);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      XYDataItem xYDataItem1 = xYSeries0.remove(0);
      xYSeries0.add(xYDataItem1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((double) 0, 4285.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1350()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      Date date0 = simpleTimePeriod0.getEnd();
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      XYSeries xYSeries2 = new XYSeries(integer0, true, false);
      XYSeries xYSeries3 = xYSeries1.createCopy(2, 1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(number0, number0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test423()  throws Throwable  {
    try {
      Second second0 = new Second();
      XYSeries xYSeries0 = new XYSeries(second0, true);
      Stack<Object> stack0 = new Stack<Object>();
      XYSeries xYSeries1 = new XYSeries(second0, true, true);
      XYSeries xYSeries2 = xYSeries1.createCopy((-985), 59);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Null 'x' argument.
      xYSeries2.addOrUpdate((Number) null, (Number) 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-1.0), (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13959()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.ONE;
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar((-1), (-1), 1896, (-2847), (-2847));
      Year year0 = new Year((-773));
      RegularTimePeriod regularTimePeriod0 = year0.previous();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(2.0, (double) (-773));
      Object object0 = new Object();
      xYSeries0.add(0.0, 1.0, true);
      boolean boolean0 = xYSeries0.equals(year0);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((-1.7976931348623157E308), 901.1961609315873);
      XYDataItem xYDataItem2 = xYSeries0.addOrUpdate((Number) 9999, (Number) bigInteger0);
      XYDataItem xYDataItem3 = xYSeries0.addOrUpdate((Number) (-9999), (Number) 9999);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((Number) (-9999), (Number) (-9999));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13930()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add(0.0, 0.0, true);
      FileSystemHandling fileSystemHandling0 = new FileSystemHandling();
      xYSeries0.add(793.819, 0.0, true);
      Date date0 = simpleTimePeriod0.getEnd();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(170.8311510346279, (-1335.5550660778981));
      xYSeries0.add((Number) integer0, (Number) integer0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, 170.8311510346279);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13295()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.ONE;
      BigInteger bigInteger1 = BigInteger.ZERO;
      short short0 = bigInteger0.shortValueExact();
      Date date0 = simpleTimePeriod0.getEnd();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1055.7181342), 0.0);
      long long0 = bigInteger0.longValue();
      BigInteger bigInteger2 = BigInteger.ONE;
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate_orig(bigInteger2, bigInteger0);
      boolean boolean0 = xYSeries0.equals(date0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((Number) bigInteger0, (Number) bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13892()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add(0.0, 0.0, false);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-2323.99771), (-248.71336558454962));
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate_orig(integer0, integer0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-2323.99771), (-248.71336558454962));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13844()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add(0.0, 0.0, true);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-2323.99771), (-248.71336558454962));
      xYSeries0.add((Number) integer0, (Number) integer0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-2323.99771), 0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13788()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      BigInteger bigInteger0 = BigInteger.TEN;
      short short0 = bigInteger0.shortValueExact();
      Date date0 = simpleTimePeriod0.getEnd();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((double) (short)10, 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((double) (short)10, (double) (short)10);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13764()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      XYSeries xYSeries2 = (XYSeries)xYSeries1.clone();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-1.0), (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13738()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.ONE;
      short short0 = bigInteger0.shortValueExact();
      short short1 = bigInteger0.shortValueExact();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(873.31541, 0.0);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate_orig(bigInteger0, bigInteger0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(873.31541, (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13682()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add(0.0, 0.0, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.setDescription("A(Es`8uay=|+E4wum");
      xYSeries0.add(0.0, (Number) integer0);
      BigInteger bigInteger0 = BigInteger.ZERO;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, (-710.4));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13652()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Date date0 = simpleTimePeriod0.getEnd();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(4015.47542, Double.NaN);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(Double.NaN, (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13606()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add(0.0, 0.0, true);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) integer0, number0);
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries0);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      CategoryTableXYDataset categoryTableXYDataset1 = new CategoryTableXYDataset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, 0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13480()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.TEN;
      boolean boolean0 = bigInteger0.testBit(1494);
      short short0 = bigInteger0.shortValueExact();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(1.0, (double) (short)10);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate_orig(bigInteger0, bigInteger0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((double) (short)10, 1.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13467()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.ONE;
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar((-1), (-1), 1896, (-2847), (-2847));
      BigInteger bigInteger1 = bigInteger0.pow(1896);
      Year year0 = new Year();
      RegularTimePeriod regularTimePeriod0 = year0.previous();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(2.0, (double) (-773));
      Object object0 = new Object();
      xYSeries0.add(0.0, 1.0, true);
      boolean boolean0 = xYSeries0.equals(year0);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((-1.7976931348623157E308), 901.1961609315873);
      XYDataItem xYDataItem2 = xYSeries0.addOrUpdate((Number) 9999, (Number) bigInteger0);
      boolean boolean1 = xYSeries0.getAllowDuplicateXValues();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, 0.3434712138744977);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13195()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.DEFAULT_LAYER;
      xYSeries0.add(0.5, (Number) integer0);
      xYSeries0.add((-2256.89098070812), (-1.0), true);
      xYSeries0.add(Double.NaN, 0.5, false);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(1821.1584632, (Number) integer0);
      Number number0 = xYSeries0.getX(0);
      Object object0 = xYSeries0.clone();
      XYSeries xYSeries1 = xYSeries0.createCopy(978, 1);
      XYDataItem xYDataItem0 = xYSeries1.addOrUpdate(number0, number0);
      Instant instant0 = MockInstant.ofEpochMilli(523L);
      ZoneOffset zoneOffset0 = ZoneOffset.ofTotalSeconds(2917);
      ZonedDateTime zonedDateTime0 = MockInstant.atZone(instant0, zoneOffset0);
      MinguoDate minguoDate0 = MockMinguoDate.from(zonedDateTime0);
      boolean boolean0 = simpleTimePeriod0.equals(minguoDate0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(169.528468741451, 0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13079()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.ONE;
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar((-1), (-1), 1896, (-2847), (-2847));
      Year year0 = new Year((-1));
      RegularTimePeriod regularTimePeriod0 = year0.previous();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(2.0, (double) (-773));
      Object object0 = new Object();
      xYSeries0.add(0.0, 1.0, true);
      boolean boolean0 = xYSeries0.equals(year0);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((-1.7976931348623157E308), 901.1961609315873);
      XYDataItem xYDataItem2 = xYSeries0.addOrUpdate((Number) 9999, (Number) bigInteger0);
      boolean boolean1 = xYSeries0.getAllowDuplicateXValues();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, 0.8);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13032()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.TEN;
      short short0 = bigInteger0.shortValueExact();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(1.0, (-1.0));
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate_orig(bigInteger0, bigInteger0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((double) (short)10, 1.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13029()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.ONE;
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar((-1), (-1), 1896, (-2847), (-2847));
      Year year0 = new Year((-773));
      RegularTimePeriod regularTimePeriod0 = year0.previous();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(2.0, (double) (-773));
      String string0 = bigInteger0.toString(0);
      Object object0 = new Object();
      xYSeries0.add(0.0, 1.0, true);
      boolean boolean0 = xYSeries0.equals(year0);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((-1.7976931348623157E308), 901.1961609315873);
      XYDataItem xYDataItem2 = xYSeries0.addOrUpdate((Number) 9999, (Number) bigInteger0);
      boolean boolean1 = xYSeries0.getAllowDuplicateXValues();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, 0.8);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12918()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add(0.0, 0.0, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.setDescription("A(Es`8uay=|+E4wum");
      xYSeries0.add(0.0, (Number) integer0);
      BigInteger bigInteger0 = BigInteger.ZERO;
      xYSeries0.add(0.5, (Number) bigInteger0, false);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, (-710.4));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12912()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add(0.0, 0.0, true);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-2323.99771), (-248.71336558454962));
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate_orig(integer0, integer0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-2323.99771), (-248.71336558454962));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12661()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.TEN;
      short short0 = bigInteger0.shortValueExact();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(1.0, (double) (short)10);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate_orig(bigInteger0, bigInteger0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((double) (short)10, 1.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10314()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add(0.0, 0.0, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.setDescription("A(Es`8uay=|+E4wum");
      xYSeries0.add(0.0, (Number) integer0);
      BigInteger bigInteger0 = BigInteger.ZERO;
      xYSeries0.add(0.5, (Number) bigInteger0, false);
      Date date0 = simpleTimePeriod0.getStart();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, (-710.4));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10234()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.ONE;
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar((-1), (-1), 1896, (-2847), (-2847));
      Year year0 = new Year((-773));
      RegularTimePeriod regularTimePeriod0 = year0.previous();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(2.0, (double) (-773));
      Object object0 = new Object();
      xYSeries0.add(0.0, 1.0, true);
      boolean boolean0 = xYSeries0.equals(year0);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((-1.7976931348623157E308), 901.1961609315873);
      XYDataItem xYDataItem2 = xYSeries0.addOrUpdate((Number) 9999, (Number) bigInteger0);
      boolean boolean1 = xYSeries0.getAllowDuplicateXValues();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, 0.8);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3489_dup1()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add(0.0, 0.0, false);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(Double.NaN, (double) 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8590()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.TEN;
      short short0 = bigInteger0.shortValueExact();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((double) (short)10, 1957.938853752229);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((Number) bigInteger0, (Number) bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11543()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.ONE;
      Integer integer0 = JLayeredPane.PALETTE_LAYER;
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer0);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate_orig(bigInteger0, integer0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((Number) integer0, (Number) integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9296()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.TEN;
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), (-1.0));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-1.0), (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13234()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.ZERO;
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((Number) integer0, (Number) bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1385()  throws Throwable  {
    try {
      Week week0 = new Week(1800, 1800);
      XYSeries xYSeries0 = new XYSeries(week0, false, true);
      byte[] byteArray0 = new byte[5];
      byteArray0[0] = (byte)90;
      byteArray0[1] = (byte)48;
      byteArray0[2] = (byte)90;
      byteArray0[3] = (byte)48;
      byteArray0[4] = (byte)62;
      BigInteger bigInteger0 = new BigInteger(byteArray0);
      DefaultWindDataset defaultWindDataset0 = new DefaultWindDataset();
      XYSeries xYSeries1 = new XYSeries((byte)90, true);
      XYDataItem xYDataItem0 = xYSeries1.addOrUpdate_orig((byte)48, 53);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Null 'x' argument.
      xYSeries0.addOrUpdate((Number) null, (Number) bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.ONE;
      Integer integer0 = new Integer(2259);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((Number) integer0, (Number) bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup1()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-1.0), (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19725()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries1);
      xYSeries0.add((double) 2, (Number) integer0, false);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries1.fireSeriesChanged();
      boolean boolean1 = xYSeries1.getAutoSort();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((double) 2, 702.74232209279);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19565()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Integer integer1 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add(27.4, (Number) integer1);
      xYSeries0.add(1553.82260465, 1553.82260465, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer1);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals((Object) null);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-109.3366851), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, 27.4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19433()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Double double0 = (Double)xYSeries0.getX(2);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries1);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate_orig(integer0, integer0);
      XYSeries xYSeries2 = new XYSeries(double0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((Number) double0, (Number) double0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19391()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      XYDataItem xYDataItem0 = xYSeries1.remove(2);
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries1);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((-1.0), 0.0);
      xYSeries0.add(0.0, (Number) integer0, false);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      boolean boolean1 = xYSeries1.getAutoSort();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-1.0), (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19123()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      Date date0 = simpleTimePeriod0.getEnd();
      Date date1 = simpleTimePeriod0.getStart();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-1.0), (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1344()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(number0);
      int int1 = xYSeries1.indexOf(integer0);
      boolean boolean1 = simpleTimePeriod0.equals(xYSeries1);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-1.0), (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1168()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      XYDataItem xYDataItem0 = xYSeries1.remove(2);
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries1);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      boolean boolean1 = xYSeries1.getAutoSort();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-1.0), (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test903()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      int int1 = xYSeries1.indexOf(integer0);
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries1);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-1.0), (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1116()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-1.0), (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16815()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.DEFAULT_LAYER;
      xYSeries0.add((-1.0), (Number) integer0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-1.0), (-1437.0851174843));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18374()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add((double) 1, (Number) integer0);
      Number number0 = xYSeries0.getX(1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(number0, (Number) integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18470()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      Integer integer0 = new Integer(2);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0);
      xYSeries0.add((Number) integer0, (Number) integer0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((double) 2, (double) 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6_dup1()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.ONE;
      Integer integer0 = new Integer(2259);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((Number) integer0, (Number) bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8420()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries1);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      XYDataItem xYDataItem1 = xYSeries1.addOrUpdate((double) 2, (double) 2);
      Integer integer1 = new Integer(2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries1.addOrUpdate(number0, (Number) integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8400()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(1);
      Object object0 = xYSeries0.clone();
      MockDate mockDate0 = new MockDate();
      OHLCDataItem[] oHLCDataItemArray0 = new OHLCDataItem[2];
      OHLCDataItem oHLCDataItem0 = new OHLCDataItem(mockDate0, (-1284.3893885), 4172.66507, 1, 4172.66507, 2);
      oHLCDataItemArray0[0] = oHLCDataItem0;
      OHLCDataItem oHLCDataItem1 = new OHLCDataItem(mockDate0, 4172.66507, (-1284.3893885), 1.0, (-1.0), (-1284.3893885));
      oHLCDataItemArray0[1] = oHLCDataItem1;
      DefaultOHLCDataset defaultOHLCDataset0 = new DefaultOHLCDataset(simpleTimePeriod0, oHLCDataItemArray0);
      Date date0 = defaultOHLCDataset0.getXDate(1, 1);
      SimpleTimePeriod simpleTimePeriod1 = new SimpleTimePeriod(mockDate0, date0);
      Object object1 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(simpleTimePeriod1);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(4520.127569836, (double) 1);
      xYSeries0.add(0.0, 0.0, true);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      XYSeries xYSeries1 = new XYSeries(oHLCDataItem0, false);
      xYSeries1.fireSeriesChanged();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, 1568.786881684);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8386()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-2106.983065051831), (Number) integer0);
      xYSeries0.add(0.07734350058623132, 0.0, true);
      int int0 = xYSeries0.getItemCount();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-2106.983065051831), (-570.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8367()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      MatrixSeries matrixSeries0 = new MatrixSeries("", 2, 2);
      Number number1 = matrixSeries0.getItem(2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(number1, number1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8289()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((-2106.983065051831), (Number) integer0);
      xYSeries0.add(0.0, 897.79985413077, true);
      int int0 = xYSeries0.getItemCount();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, (-2106.983065051831));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8199()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      SimpleTimePeriod simpleTimePeriod1 = new SimpleTimePeriod(0L, 0L);
      Object object1 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object1);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-942.017694), 1618.31673);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-942.017694), (-942.017694));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8104()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries1);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries1.addOrUpdate(0.0, 2458.66557);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8008()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Date date0 = simpleTimePeriod0.getStart();
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-1.0), (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7934()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.DEFAULT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      Integer integer1 = new Integer(2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(number0, number0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4088()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      Date date0 = simpleTimePeriod0.getEnd();
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-1.0), (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3388()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      SimpleTimePeriod simpleTimePeriod1 = new SimpleTimePeriod(2, 2);
      boolean boolean0 = simpleTimePeriod1.equals(number0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((double) 2, 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((double) 2, 0.0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2196()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-1.0), (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1456()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      Integer integer1 = new Integer(2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(number0, number0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test672()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.TEN;
      Integer integer0 = JLayeredPane.MODAL_LAYER;
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((Number) integer0, (Number) bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3890()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.TEN;
      Integer integer0 = JLayeredPane.PALETTE_LAYER;
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((Number) integer0, (Number) bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test576()  throws Throwable  {
    try {
      SerialDate serialDate0 = SerialDate.createInstance(305);
      Day day0 = new Day(serialDate0);
      Hour hour0 = new Hour((-900), day0);
      XYSeries xYSeries0 = new XYSeries(hour0, true, false);
      XYSeries xYSeries1 = xYSeries0.createCopy(0, 2);
      Double double0 = new Double(261.5603487312);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Null 'x' argument.
      xYSeries0.addOrUpdate((Number) null, (Number) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6_dup2()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.ONE;
      Integer integer0 = new Integer(2259);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((Number) integer0, (Number) bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11427()  throws Throwable  {
    try {
      Hour hour0 = new Hour();
      XYSeries xYSeries0 = new XYSeries(hour0);
      xYSeries0.add((Number) 0, (Number) 23);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add((-2.147483648E9), (Number) 23);
      Number number0 = xYSeries0.getX(0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, (-2.147483648E9));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11412()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.DRAG_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      boolean boolean0 = xYSeries0.isEmpty();
      Number number0 = xYSeries0.getX(2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, (double) 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11355()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      XYSeries xYSeries1 = new XYSeries(integer0, true, true);
      xYSeries0.fireSeriesChanged();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(1.5, 1.5);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(1.5, (-1436.056171));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10956()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, (double) 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10756()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      xYSeries0.fireSeriesChanged();
      Stack<XYDatasetTableModel> stack0 = new Stack<XYDatasetTableModel>();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(0.0, 2.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      CategoryTableXYDataset categoryTableXYDataset1 = new CategoryTableXYDataset();
      BasicLabelUI basicLabelUI0 = new BasicLabelUI();
      xYSeries0.addPropertyChangeListener(basicLabelUI0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(Double.NaN, 1164.894738574783);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10068()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      boolean boolean0 = xYSeries0.equals(integer0);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, (double) 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test309()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      Stack<Object> stack0 = new Stack<Object>();
      xYSeries1.data = (List) stack0;
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries1);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-1.0), (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2046()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((-1.0), (-1.0));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8152()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.DRAG_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate(0.0, (double) 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11489()  throws Throwable  {
    try {
      Month month0 = new Month(6, 6);
      XYSeries xYSeries0 = new XYSeries(month0);
      XYSeries xYSeries1 = xYSeries0.createCopy((-276), 0);
      xYSeries0.clear();
      LinkedList<Object> linkedList0 = new LinkedList<Object>();
      Integer integer0 = new Integer(0);
      xYSeries0.fireSeriesChanged();
      Stack<XYDatasetTableModel> stack0 = new Stack<XYDatasetTableModel>();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((double) 0, 2.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      CategoryTableXYDataset categoryTableXYDataset1 = new CategoryTableXYDataset();
      BasicLabelUI basicLabelUI0 = new BasicLabelUI();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      xYSeries0.addOrUpdate((Number) integer0, (Number) integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}