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

public class PassingTests {

public void test3489()  throws Throwable  {
    try {
      Week week0 = new Week();
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar();
      XYSeries xYSeries0 = new XYSeries(mockGregorianCalendar0);
      Integer integer0 = JLayeredPane.POPUP_LAYER;
      xYSeries0.add((double) 53, (Number) integer0, false);
      xYSeries0.add((double) 53, (Number) 53, false);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(229.081, 0.0);
      xYSeries0.add(0.0, (Number) 1);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 4, Size: 4
      xYSeries0.createCopy(1, Integer.MAX_VALUE);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test767()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      categoryTableXYDataset0.getEndX(2, (-939));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11438()  throws Throwable  {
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
      XYDataItem xYDataItem0 = xYSeries1.addOrUpdate((-3935.3852510502616), 0.0);
      XYSeries xYSeries2 = xYSeries1.createCopy(1, 1);
      BigInteger bigInteger0 = BigInteger.ONE;
      XYDataItem xYDataItem1 = xYSeries1.addOrUpdate((Number) integer0, (Number) integer0);
      XYDataItem xYDataItem2 = xYSeries2.addOrUpdate(number0, (Number) integer0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -5, Size: 5
      xYSeries1.addOrUpdate_orig(number0, integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10981()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Object object0 = new Object();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      xYSeries0.setDescription("puO}e7");
      Number number0 = xYSeries0.getX(2);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      boolean boolean1 = simpleTimePeriod0.equals(xYSeries1);
      xYSeries1.setKey(integer0);
      XYDataItem xYDataItem0 = xYSeries1.addOrUpdate((-3935.3852510502616), 0.0);
      XYSeries xYSeries2 = xYSeries1.createCopy(1, 1);
      boolean boolean2 = xYSeries2.equals(number0);
      BigInteger bigInteger0 = BigInteger.ONE;
      XYDataItem xYDataItem1 = xYSeries1.addOrUpdate((Number) integer0, (Number) integer0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -5, Size: 5
      xYSeries1.addOrUpdate_orig(number0, integer0);
    }

public void test6893()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      Integer integer0 = JLayeredPane.PALETTE_LAYER;
      boolean boolean0 = false;
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, false, false);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) integer0, (Number) integer0);
      double double0 = (-499.7891013144954);
      double double1 = (-1.7976931348623157E308);
      // Undeclared exception: org.jfree.data.general.SeriesException
      // X-value already exists.
      xYSeries0.add((Number) integer0, (Number) integer0, false);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5470()  throws Throwable  {
    try {
      Millisecond millisecond0 = new Millisecond();
      XYSeries xYSeries0 = new XYSeries(millisecond0, false, false);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add((double) 999, (Number) 0);
      Number number0 = xYSeries0.getX(0);
      Object object0 = xYSeries0.clone();
      xYSeries0.clear();
      XYSeries xYSeries1 = xYSeries0.createCopy(910, (-451));
      Object object1 = xYSeries0.clone();
      XYDataItem xYDataItem0 = xYSeries1.addOrUpdate((double) 0, (double) (-451));
      xYSeries0.fireSeriesChanged();
      XYSeries xYSeries2 = new XYSeries(millisecond0, false);
      XYDataItem xYDataItem1 = xYSeries2.addOrUpdate((double) (-451), 0.0);
      int int1 = xYSeries2.hashCode();
      double[][] doubleArray0 = xYSeries2.toArray();
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 1, Size: 1
      xYSeries1.createCopy(0, 910);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3390()  throws Throwable  {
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
      XYSeries xYSeries2 = xYSeries1.createCopy(1, 1);
      BigInteger bigInteger0 = BigInteger.ONE;
      XYDataItem xYDataItem0 = xYSeries1.addOrUpdate((Number) integer0, (Number) integer0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -4, Size: 4
      xYSeries1.addOrUpdate_orig(number0, integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12851()  throws Throwable  {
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
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -3, Size: 3
      xYSeries0.addOrUpdate_orig(bigInteger0, bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1364()  throws Throwable  {
    try {
      FixedMillisecond fixedMillisecond0 = new FixedMillisecond(0L);
      XYSeries xYSeries0 = new XYSeries(fixedMillisecond0, false, false);
      XYSeries xYSeries1 = xYSeries0.createCopy((-2445), 0);
      XYDataItem xYDataItem0 = new XYDataItem((double) 0L, 0.0);
      xYSeries1.add(xYDataItem0, false);
      double[][] doubleArray0 = xYSeries1.toArray();
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate(0.0, 2941.1741011148074);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      xYSeries0.getX((-2445));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test815()  throws Throwable  {
    try {
      FixedMillisecond fixedMillisecond0 = new FixedMillisecond((-1103L));
      XYSeries xYSeries0 = new XYSeries(fixedMillisecond0);
      Year year0 = new Year(0);
      RegularTimePeriod regularTimePeriod0 = year0.previous();
      XYSeries xYSeries1 = new XYSeries(year0);
      xYSeries1.clear();
      XYSeries xYSeries2 = new XYSeries(year0, true, true);
      XYDataItem xYDataItem0 = xYSeries1.addOrUpdate(2345.9627, 1.0);
      byte[] byteArray0 = new byte[4];
      byteArray0[0] = (byte)48;
      byteArray0[1] = (byte)62;
      byteArray0[2] = (byte)90;
      byteArray0[3] = (byte) (-15);
      BigInteger bigInteger0 = new BigInteger(byteArray0);
      // Undeclared exception: org.jfree.data.general.SeriesException
      // No observation for x = 9999
      xYSeries1.update(9999, bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18110()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Date date0 = simpleTimePeriod0.getEnd();
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((double) 2, 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      Date date1 = simpleTimePeriod0.getStart();
      xYSeries0.fireSeriesChanged();
      Date date2 = simpleTimePeriod0.getEnd();
      XYDataItem xYDataItem1 = xYSeries0.getDataItem(2);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -4, Size: 4
      xYSeries0.addOrUpdate_orig(number0, number0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16445()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Date date0 = simpleTimePeriod0.getEnd();
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((double) 2, 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      Date date1 = simpleTimePeriod0.getEnd();
      XYDataItem xYDataItem1 = xYSeries0.getDataItem(2);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -4, Size: 4
      xYSeries0.addOrUpdate_orig(number0, number0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13932()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Date date0 = simpleTimePeriod0.getStart();
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -4, Size: 4
      xYSeries0.addOrUpdate_orig(number0, number0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4131()  throws Throwable  {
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
      xYSeries1.add(1.0, number0, true);
      xYSeries0.add((Number) integer0, number0, true);
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries1);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      boolean boolean1 = xYSeries1.getAutoSort();
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -5, Size: 5
      xYSeries0.addOrUpdate_orig(number0, integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3526()  throws Throwable  {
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
      xYSeries0.setNotify(false);
      int int1 = xYSeries1.indexOf(integer0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(852.91794, (double) (-1));
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -3, Size: 3
      xYSeries1.addOrUpdate_orig(number0, number0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16480()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      double double0 = (-705.2493979730845);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, false, false);
      xYSeries0.add((-705.2493979730845), 0.0, false);
      int int0 = xYSeries0.getItemCount();
      double double1 = 3383.9384767;
      Integer integer0 = JLayeredPane.DEFAULT_LAYER;
      xYSeries0.add(3383.9384767, (Number) integer0);
      boolean boolean0 = simpleTimePeriod0.equals(integer0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(3383.9384767, (-705.2493979730845));
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      Long long0 = new Long(1);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 2, Size: 2
      xYSeries0.createCopy(1, 1098);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9857()  throws Throwable  {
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
      XYDataItem xYDataItem0 = xYSeries0.getDataItem(2);
      xYSeries1.add(1.0, (Number) double0, false);
      XYSeries xYSeries2 = new XYSeries(double0, false, false);
      xYSeries2.add((Number) double0, (Number) integer0, false);
      Object object0 = new Object();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      XYSeries xYSeries3 = new XYSeries(xYDataItem0);
      XYDataItem xYDataItem1 = xYSeries3.addOrUpdate((-1.0), Double.NaN);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 2, Size: 1
      xYSeries3.createCopy(2, 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5470_dup1()  throws Throwable  {
    try {
      Year year0 = new Year();
      XYSeries xYSeries0 = new XYSeries(year0, true);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) (-9999), (Number) (-9999));
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((double) 9999, (double) 9999);
      Class<Object> class0 = Object.class;
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat();
      Date date0 = mockSimpleDateFormat0.get2DigitYearStart();
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "");
      RegularTimePeriod regularTimePeriod0 = RegularTimePeriod.createInstance(class0, date0, simpleTimeZone0);
      long long0 = year0.getMiddleMillisecond();
      xYSeries0.add((double) 9999, 0.0, true);
      Object object0 = xYSeries0.clone();
      boolean boolean0 = xYSeries0.getAutoSort();
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 3
      xYSeries0.addOrUpdate_orig((-9999), (-9999));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2222()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      Date date0 = simpleTimePeriod0.getStart();
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      Object object0 = xYSeries0.clone();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries1);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -3, Size: 3
      xYSeries1.addOrUpdate_orig(number0, integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1798()  throws Throwable  {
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
      List list0 = xYSeries1.getItems();
      XYDataItem xYDataItem1 = xYSeries1.addOrUpdate((double) (-1), 2.0);
      xYSeries0.setMaximumItemCount(0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 0, Size: 0
      xYSeries0.getX(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7975()  throws Throwable  {
    try {
      Quarter quarter0 = new Quarter();
      XYSeries xYSeries0 = new XYSeries(quarter0, true, false);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-3448.822889949107), (double) 1);
      DefaultTableXYDataset defaultTableXYDataset0 = new DefaultTableXYDataset(false);
      Object object0 = defaultTableXYDataset0.clone();
      List list0 = xYSeries0.getItems();
      defaultTableXYDataset0.setIntervalPositionFactor(1);
      xYSeries0.removeChangeListener(defaultTableXYDataset0);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate_orig(1, 4);
      XYDataItem xYDataItem2 = xYSeries0.addOrUpdate_orig(1, 4);
      XYDataItem xYDataItem3 = xYSeries0.addOrUpdate((-3448.822889949107), (-1038.20823696));
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Index outside valid range.
      defaultTableXYDataset0.getSeries(1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7635()  throws Throwable  {
    try {
      Quarter quarter0 = new Quarter();
      XYSeries xYSeries0 = new XYSeries(quarter0, true, false);
      xYSeries0.add((double) 1, (Number) 1);
      double double0 = 2259.4656180877;
      xYSeries0.add((-2341.0), 2259.4656180877, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.setNotify(false);
      xYSeries0.add(0.0, (Number) 4);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      MockDate mockDate0 = new MockDate();
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(mockDate0, mockDate0);
      Object object1 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object1);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-2341.0), (double) 2);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate(2259.4656180877, 0.0);
      Integer integer0 = JLayeredPane.DRAG_LAYER;
      // Undeclared exception: org.jfree.data.general.SeriesException
      // X-value already exists.
      xYSeries0.add((Number) 1, (Number) integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5155()  throws Throwable  {
    try {
      Quarter quarter0 = new Quarter();
      XYSeries xYSeries0 = new XYSeries(quarter0, true, false);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-3448.822889949107), (double) 1);
      SynthSplitPaneUI synthSplitPaneUI0 = new SynthSplitPaneUI();
      xYSeries0.addPropertyChangeListener(synthSplitPaneUI0);
      DefaultTableXYDataset defaultTableXYDataset0 = new DefaultTableXYDataset(false);
      Object object0 = defaultTableXYDataset0.clone();
      List list0 = xYSeries0.getItems();
      defaultTableXYDataset0.setIntervalPositionFactor(1);
      xYSeries0.removeChangeListener(defaultTableXYDataset0);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate_orig(4, 4);
      XYDataItem xYDataItem2 = xYSeries0.addOrUpdate_orig(1, 4);
      XYDataItem xYDataItem3 = xYSeries0.addOrUpdate_orig(1, 4);
      boolean boolean0 = xYSeries0.getAllowDuplicateXValues();
      double[][] doubleArray0 = xYSeries0.toArray();
      XYDataItem xYDataItem4 = xYSeries0.addOrUpdate((double) 4, (-2064.769744378368));
      Integer integer0 = new Integer(9);
      XYDataItem xYDataItem5 = new XYDataItem((-2064.769744378368), (double) 1);
      int int0 = xYSeries0.getItemCount();
      // Undeclared exception: org.jfree.data.general.SeriesException
      // X-value already exists.
      xYSeries0.add((Number) 4, (Number) 4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4864()  throws Throwable  {
    try {
      Quarter quarter0 = new Quarter();
      XYSeries xYSeries0 = new XYSeries(quarter0, true, false);
      xYSeries0.add((double) 1, (Number) 1);
      xYSeries0.add((-2341.0), 2259.4656180877, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.setNotify(false);
      xYSeries0.add(0.0, (Number) 4);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      MockDate mockDate0 = new MockDate();
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(mockDate0, mockDate0);
      Object object1 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object1);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-2341.0), (double) 2);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate(2259.4656180877, 0.0);
      Integer integer0 = JLayeredPane.DRAG_LAYER;
      // Undeclared exception: org.jfree.data.general.SeriesException
      // X-value already exists.
      xYSeries0.add((Number) 1, (Number) integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4012()  throws Throwable  {
    try {
      Quarter quarter0 = new Quarter();
      XYSeries xYSeries0 = new XYSeries(quarter0, true, false);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-3448.822889949107), (double) 1);
      DefaultTableXYDataset defaultTableXYDataset0 = new DefaultTableXYDataset(false);
      Object object0 = defaultTableXYDataset0.clone();
      List list0 = xYSeries0.getItems();
      defaultTableXYDataset0.setIntervalPositionFactor(1);
      xYSeries0.removeChangeListener(defaultTableXYDataset0);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate_orig(1, 4);
      XYDataItem xYDataItem2 = xYSeries0.addOrUpdate_orig(1, 4);
      boolean boolean0 = xYSeries0.getAllowDuplicateXValues();
      double[][] doubleArray0 = xYSeries0.toArray();
      XYDataItem xYDataItem3 = xYSeries0.addOrUpdate((double) 4, (-2064.769744378368));
      int int0 = 5;
      Integer integer0 = new Integer(5);
      XYDataItem xYDataItem4 = xYSeries0.addOrUpdate((Number) 4, (Number) 4);
      int int1 = xYSeries0.getItemCount();
      // Undeclared exception: org.jfree.data.general.SeriesException
      // X-value already exists.
      xYSeries0.add((Number) 4, (Number) 4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3679()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Date date0 = simpleTimePeriod0.getEnd();
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -4, Size: 4
      xYSeries0.addOrUpdate_orig(number0, number0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1269()  throws Throwable  {
    try {
      Quarter quarter0 = new Quarter();
      XYSeries xYSeries0 = new XYSeries(quarter0, true, false);
      DefaultTableXYDataset defaultTableXYDataset0 = new DefaultTableXYDataset(false);
      List list0 = xYSeries0.getItems();
      defaultTableXYDataset0.setIntervalPositionFactor(1);
      xYSeries0.removeChangeListener(defaultTableXYDataset0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate_orig(1, 4);
      boolean boolean0 = xYSeries0.getAllowDuplicateXValues();
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate_orig(1, 4);
      boolean boolean1 = xYSeries0.getAllowDuplicateXValues();
      double[][] doubleArray0 = xYSeries0.toArray();
      XYDataItem xYDataItem2 = xYSeries0.addOrUpdate((double) 4, (-2065.0396));
      xYSeries0.add((-3931.07565317), 0.8, true);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Null 'item' argument.
      xYSeries0.add((XYDataItem) null, false);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test525()  throws Throwable  {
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
      int int1 = xYSeries1.getItemCount();
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      xYSeries1.getDataItem((-4626));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test68()  throws Throwable  {
    try {
      SerialDate serialDate0 = SerialDate.createInstance(305);
      Day day0 = new Day(serialDate0);
      Hour hour0 = new Hour((-900), day0);
      XYSeries xYSeries0 = new XYSeries(hour0, true, false);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(1.0, (double) (-1));
      XYDataItem xYDataItem1 = xYSeries0.getDataItem(0);
      int int0 = xYSeries0.hashCode();
      xYSeries0.clear();
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      xYSeries0.updateByIndex((-3205), 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11546()  throws Throwable  {
    try {
      Month month0 = new Month(6, 6);
      XYSeries xYSeries0 = new XYSeries(month0);
      XYSeries xYSeries1 = xYSeries0.createCopy((-276), 0);
      xYSeries0.clear();
      LinkedList<Object> linkedList0 = new LinkedList<Object>();
      Integer integer0 = new Integer(0);
      xYSeries0.fireSeriesChanged();
      Stack<XYDatasetTableModel> stack0 = new Stack<XYDatasetTableModel>();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(0.0, 2.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      CategoryTableXYDataset categoryTableXYDataset1 = new CategoryTableXYDataset();
      BasicLabelUI basicLabelUI0 = new BasicLabelUI();
      xYSeries0.addPropertyChangeListener(basicLabelUI0);
      XYDataItem xYDataItem1 = xYSeries1.addOrUpdate((double) 6, 0.0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 1
      xYSeries0.addOrUpdate_orig(integer0, integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11490()  throws Throwable  {
    try {
      Hour hour0 = new Hour();
      XYSeries xYSeries0 = new XYSeries(hour0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((double) 0, (double) 23);
      SynthLabelUI synthLabelUI0 = new SynthLabelUI();
      xYSeries0.addPropertyChangeListener(synthLabelUI0);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate(274.36855, 0.0);
      XYDataItem xYDataItem2 = xYSeries0.addOrUpdate((Number) 23, (Number) 23);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 3
      xYSeries0.addOrUpdate_orig(0, 23);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11462()  throws Throwable  {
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
      JButton jButton0 = new JButton("org.jfree.data.xy.XYSeries");
      boolean boolean0 = basicLabelUI0.contains(jButton0, 1278, 2949);
      xYSeries0.addPropertyChangeListener(basicLabelUI0);
      XYDataItem xYDataItem1 = xYSeries1.addOrUpdate((double) 6, 0.0);
      XYDataItem xYDataItem2 = xYSeries1.addOrUpdate((Number) integer0, (Number) integer0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 2
      xYSeries1.addOrUpdate_orig(integer0, integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test919()  throws Throwable  {
    try {
      Month month0 = new Month();
      RegularTimePeriod regularTimePeriod0 = month0.previous();
      Calendar calendar0 = MockCalendar.getInstance();
      month0.peg(calendar0);
      XYSeries xYSeries0 = new XYSeries(regularTimePeriod0, false, false);
      xYSeries0.setDescription("0P1pkXnV");
      RegularTimePeriod regularTimePeriod1 = month0.next();
      Float float0 = new Float(4236.1725907059);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(Double.NaN, 4236.1725907059);
      // Undeclared exception: org.jfree.data.general.SeriesException
      // X-value already exists.
      xYSeries0.add(Double.NaN, (Number) float0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2696()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      MockDate mockDate0 = new MockDate(0L);
      Day day0 = new Day(mockDate0);
      Year year0 = new Year(4);
      Week week0 = new Week(29, year0);
      XYSeries xYSeries0 = new XYSeries(week0, false);
      BigInteger bigInteger0 = BigInteger.ONE;
      xYSeries0.setMaximumItemCount(53);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) (-9999), (Number) 53);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((Number) (-9999), (Number) (-9999));
      XYSeries xYSeries1 = new XYSeries(bigInteger0, true);
      // Undeclared exception: org.jfree.data.general.SeriesException
      // No observation for x = 53
      xYSeries1.update(53, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3812()  throws Throwable  {
    try {
      Second second0 = new Second();
      Date date0 = second0.getStart();
      TimeSeriesDataItem timeSeriesDataItem0 = new TimeSeriesDataItem((RegularTimePeriod) second0, (Number) 59);
      RegularTimePeriod regularTimePeriod0 = second0.next();
      XYSeries xYSeries0 = new XYSeries(timeSeriesDataItem0, true);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(5199.56, (double) (-1811));
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(59, 0, (-1811));
      long long0 = second0.getLastMillisecond((Calendar) mockGregorianCalendar0);
      timeSeriesDataItem0.setValue(59);
      xYSeries0.add((double) 0, (double) 59, true);
      XYDataItem xYDataItem1 = xYSeries0.remove((Number) 0);
      Object object0 = xYDataItem1.clone();
      xYDataItem1.setY((double) 59);
      TaskSeriesCollection taskSeriesCollection0 = new TaskSeriesCollection();
      XYDataItem xYDataItem2 = xYSeries0.addOrUpdate_orig(0, 0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 2
      xYSeries0.addOrUpdate_orig(0, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3189()  throws Throwable  {
    try {
      MockDate mockDate0 = new MockDate(2886, 2886, 2886, (-1750), 364);
      Week week0 = new Week(mockDate0);
      XYSeries xYSeries0 = new XYSeries(mockDate0, true, false);
      xYSeries0.add((Number) 53, (Number) 53, true);
      OHLCDataItem oHLCDataItem0 = new OHLCDataItem(mockDate0, 368.31596688, (-1.0), (-1750), (-290.94960222), (-290.94960222));
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) 53, (Number) 1);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((Number) 53, (Number) 1);
      int int0 = 151;
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 151, Size: 1
      xYSeries0.createCopy(151, 2886);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2947()  throws Throwable  {
    try {
      Second second0 = new Second();
      Date date0 = second0.getStart();
      TimeSeriesDataItem timeSeriesDataItem0 = new TimeSeriesDataItem((RegularTimePeriod) second0, (Number) 59);
      Minute minute0 = second0.getMinute();
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "");
      Locale locale0 = Locale.forLanguageTag("");
      Calendar calendar0 = MockCalendar.getInstance((TimeZone) simpleTimeZone0, locale0);
      long long0 = second0.getLastMillisecond(calendar0);
      XYSeries xYSeries0 = new XYSeries(timeSeriesDataItem0, true);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(5199.56, (double) (-1811));
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(59, 0, (-1811));
      long long1 = second0.getLastMillisecond((Calendar) mockGregorianCalendar0);
      xYSeries0.add((double) 0, (double) 59, true);
      XYDataItem xYDataItem1 = xYSeries0.remove((Number) 0);
      xYDataItem1.setY((double) 59);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      xYSeries0.add(0.0, (Number) 59);
      XYDataItem xYDataItem2 = xYSeries1.getDataItem(0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Null 'item' argument.
      xYSeries0.add((XYDataItem) null, false);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1233()  throws Throwable  {
    try {
      Year year0 = new Year();
      Month month0 = new Month(2, year0);
      RegularTimePeriod regularTimePeriod0 = month0.next();
      Date date0 = regularTimePeriod0.getStart();
      long long0 = regularTimePeriod0.getLastMillisecond();
      XYSeries xYSeries0 = new XYSeries(regularTimePeriod0, false, false);
      Date date1 = month0.getEnd();
      Long long1 = new Long(0L);
      xYSeries0.add((Number) (-9999), (Number) long1, false);
      OHLCDataItem[] oHLCDataItemArray0 = new OHLCDataItem[6];
      OHLCDataItem oHLCDataItem0 = new OHLCDataItem(date0, (-9999), 9999, (-2522.282549973618), 9999, (-9999));
      oHLCDataItemArray0[0] = oHLCDataItem0;
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) (-9999), (Number) (-9999));
      // Undeclared exception: org.jfree.data.general.SeriesException
      // X-value already exists.
      xYSeries0.add(xYDataItem0, true);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test98()  throws Throwable  {
    try {
      MockDate mockDate0 = new MockDate((-1887), (-1887), (-1887), (-1750), 364);
      Week week0 = new Week(mockDate0);
      XYSeries xYSeries0 = new XYSeries(week0);
      XYSeries xYSeries1 = xYSeries0.createCopy((-1750), 364);
      XYDataItem xYDataItem0 = xYSeries1.addOrUpdate((Number) 1, (Number) 53);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Null 'item' argument.
      xYSeries1.add((XYDataItem) null, true);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15937()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(1.0, (-2117.042));
      BigInteger bigInteger0 = BigInteger.ONE;
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 1
      xYSeries0.addOrUpdate_orig(bigInteger0, bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15449()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(1.0, 0.0);
      BigInteger bigInteger0 = BigInteger.ONE;
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 1
      xYSeries0.addOrUpdate_orig(bigInteger0, bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14612()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(1.0, 0.0);
      BigInteger bigInteger0 = BigInteger.ONE;
      Float float0 = new Float(1.0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 1
      xYSeries0.addOrUpdate_orig(float0, bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9067()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      double double0 = 0.0;
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(1.0, 0.0);
      BigInteger bigInteger0 = BigInteger.ONE;
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 1
      xYSeries0.addOrUpdate_orig(bigInteger0, bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12868()  throws Throwable  {
    try {
      Year year0 = new Year();
      XYSeries xYSeries0 = new XYSeries(year0, false, false);
      xYSeries0.add((double) (-9999), (double) 9999, false);
      int int0 = xYSeries0.hashCode();
      XYDataItem xYDataItem0 = new XYDataItem((Number) 9999, (Number) (-9999));
      String string0 = xYDataItem0.toString();
      TimeZone timeZone0 = TimeZone.getDefault();
      Object object0 = xYDataItem0.clone();
      Locale locale0 = Locale.forLanguageTag("[9999.0, -9999.0]");
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(timeZone0, locale0);
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone((-9999), "[9999.0, -9999.0]");
      mockGregorianCalendar0.setTimeZone(simpleTimeZone0);
      year0.peg(mockGregorianCalendar0);
      xYSeries0.add(xYDataItem0, true);
      SynthRadioButtonMenuItemUI synthRadioButtonMenuItemUI0 = new SynthRadioButtonMenuItemUI();
      DateFormatSymbols dateFormatSymbols0 = DateFormatSymbols.getInstance();
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate_orig((-9999), (-9999));
      XYDataItem xYDataItem2 = xYSeries0.addOrUpdate((Number) (-9999), (Number) 9999);
      // Undeclared exception: org.jfree.data.general.SeriesException
      // X-value already exists.
      xYSeries0.add(xYDataItem0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4314()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      double double0 = 1.0;
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(1.0, 1.0);
      BigInteger bigInteger0 = BigInteger.ONE;
      boolean boolean0 = bigInteger0.equals((Object) null);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 1
      xYSeries0.addOrUpdate_orig(bigInteger0, bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2074()  throws Throwable  {
    try {
      MockDate mockDate0 = new MockDate(1988, 152, 0, 453, 152);
      TimeZone timeZone0 = TimeZone.getTimeZone("eSx@:;x]k2rr");
      mockDate0.setTime(1988);
      Second second0 = new Second(mockDate0, timeZone0);
      timeZone0.setRawOffset(1988);
      Millisecond millisecond0 = new Millisecond(152, second0);
      Second second1 = millisecond0.getSecond();
      long long0 = second0.getMiddleMillisecond();
      XYSeries xYSeries0 = new XYSeries(millisecond0, true, true);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) 999, (Number) 999);
      long long1 = mockDate0.getTime();
      int int0 = xYSeries0.indexOf(0);
      xYSeries0.add(0.0, (Number) 0, true);
      long long2 = millisecond0.getMiddleMillisecond();
      int int1 = xYSeries0.indexOf(59);
      xYSeries0.add((Number) 0, (Number) 0);
      boolean boolean0 = xYSeries0.getAllowDuplicateXValues();
      XYDataItem xYDataItem1 = xYSeries0.remove(0);
      SynthRadioButtonMenuItemUI synthRadioButtonMenuItemUI0 = new SynthRadioButtonMenuItemUI();
      DateFormatSymbols dateFormatSymbols0 = DateFormatSymbols.getInstance();
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 2
      xYSeries0.addOrUpdate_orig(0, 59);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1140()  throws Throwable  {
    try {
      Year year0 = new Year();
      XYSeries xYSeries0 = new XYSeries(year0, false, false);
      xYSeries0.add((double) (-9999), (double) 9999, false);
      int int0 = xYSeries0.hashCode();
      XYDataItem xYDataItem0 = new XYDataItem((Number) 9999, (Number) (-9999));
      String string0 = xYDataItem0.toString();
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale0 = Locale.forLanguageTag("[9999.0, -9999.0]");
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((double) (-9999), (-1925.5848173329184));
      BigInteger bigInteger0 = BigInteger.ONE;
      Integer integer0 = new Integer(1126);
      XYSeries xYSeries1 = new XYSeries(integer0, false, false);
      TaskSeriesCollection taskSeriesCollection0 = new TaskSeriesCollection();
      XYTaskDataset xYTaskDataset0 = new XYTaskDataset(taskSeriesCollection0);
      Number number0 = xYTaskDataset0.getEndX((-9999), 180);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Null 'x' argument.
      xYSeries1.addOrUpdate_orig((Number) null, number0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test316()  throws Throwable  {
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
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      xYSeries0.createCopy((-2), (-2));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test38()  throws Throwable  {
    try {
      Quarter quarter0 = new Quarter();
      XYSeries xYSeries0 = new XYSeries(quarter0, false, false);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((double) 1, (double) 4);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Null 'item' argument.
      xYSeries0.add((XYDataItem) null, false);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11298()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      MockDate mockDate0 = new MockDate(0L);
      Second second0 = new Second(mockDate0);
      Minute minute0 = new Minute();
      Second second1 = new Second((-1594), minute0);
      RegularTimePeriod regularTimePeriod0 = second1.next();
      XYSeries xYSeries1 = new XYSeries(integer0);
      Date date0 = second0.getStart();
      XYSeries xYSeries2 = xYSeries0.createCopy(5, 13);
      xYSeries1.add((-2133.86402), (double) 5, false);
      XYDataItem xYDataItem0 = xYSeries1.addOrUpdate((Number) 59, (Number) 0);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((double) 0, (-2041.72840446));
      Instant instant0 = MockInstant.now();
      SimpleTimePeriod simpleTimePeriod1 = new SimpleTimePeriod(0L, 0L);
      JToolTip jToolTip0 = new JToolTip();
      Date date1 = Date.from(instant0);
      SimpleTimePeriod simpleTimePeriod2 = new SimpleTimePeriod(mockDate0, mockDate0);
      boolean boolean0 = simpleTimePeriod2.equals(integer0);
      XYSeries xYSeries3 = new XYSeries(second0, false, false);
      double[][] doubleArray0 = xYSeries0.toArray();
      xYSeries3.add((double) 0, (-2041.72840446), false);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Null 'item' argument.
      xYSeries2.add((XYDataItem) null, true);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8744()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      xYSeries0.setMaximumItemCount(6);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      XYSeries xYSeries1 = new XYSeries(simpleTimePeriod0, false, true);
      double[][] doubleArray0 = xYSeries0.toArray();
      Object object0 = xYSeries0.clone();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Null 'item' argument.
      xYSeries0.add((XYDataItem) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3517()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((double) 2, 2072.38212048);
      XYSeries xYSeries1 = new XYSeries(simpleTimePeriod0, false, false);
      xYSeries1.add(411.029484694, 1.0, true);
      int int1 = xYSeries0.getItemCount();
      xYSeries0.add(1.0, (Number) integer0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 4, Size: 1
      xYSeries1.getX(4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2996()  throws Throwable  {
    try {
      DefaultTableXYDataset defaultTableXYDataset0 = new DefaultTableXYDataset(false);
      MockDate mockDate0 = new MockDate(2197L);
      Second second0 = new Second(mockDate0);
      RegularTimePeriod regularTimePeriod0 = second0.next();
      XYSeries xYSeries0 = new XYSeries(regularTimePeriod0);
      XYSeries xYSeries1 = xYSeries0.createCopy(820, 2020);
      xYSeries0.add((-4326.34012685), (double) 59, false);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) 59, (Number) 59);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate(1530.8966666, (double) (-44));
      Instant instant0 = MockInstant.now();
      SimpleTimePeriod simpleTimePeriod0 = null;
      simpleTimePeriod0 = new SimpleTimePeriod(9223372036854775807L, (-2290L));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1397()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.ZERO;
      BigInteger bigInteger1 = bigInteger0.pow(2265);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate_orig(bigInteger0, bigInteger0);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((-1487.0809106258448), 555.0705617535);
      int int0 = 0;
      xYSeries0.setMaximumItemCount(1895);
      XYSeries xYSeries1 = new XYSeries(simpleTimePeriod0);
      Integer integer1 = JLayeredPane.PALETTE_LAYER;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      xYSeries1.remove((Number) integer1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test141()  throws Throwable  {
    try {
      long long0 = 219L;
      MockDate mockDate0 = new MockDate(219L);
      Month month0 = new Month(mockDate0);
      XYSeries xYSeries0 = new XYSeries(month0);
      Integer integer0 = new Integer((-1252));
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) integer0, (Number) integer0);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((-13.132538095998607), 1037.0906932639662);
      long long1 = 0L;
      Instant instant0 = MockInstant.now();
      long long2 = 1000L;
      ChronoUnit chronoUnit0 = ChronoUnit.HALF_DAYS;
      Clock clock0 = MockClock.systemUTC();
      xYSeries0.add((-13.132538095998607), (-1.7976931348623157E308));
      HijrahDate hijrahDate0 = MockHijrahDate.now(clock0);
      // Undeclared exception: java.time.temporal.UnsupportedTemporalTypeException
      // Unsupported unit: HalfDays
      chronoUnit0.addTo((ChronoLocalDate) hijrahDate0, 2653L);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19()  throws Throwable  {
    try {
      long long0 = 219L;
      MockDate mockDate0 = new MockDate(219L);
      Month month0 = new Month(mockDate0);
      XYSeries xYSeries0 = new XYSeries(month0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 1037.0906932639662);
      long long1 = 0L;
      Instant instant0 = MockInstant.ofEpochSecond(0L);
      long long2 = 1000L;
      ChronoUnit chronoUnit0 = ChronoUnit.HALF_DAYS;
      Clock clock0 = MockClock.systemUTC();
      HijrahDate hijrahDate0 = MockHijrahDate.now(clock0);
      // Undeclared exception: java.time.temporal.UnsupportedTemporalTypeException
      // Unsupported unit: HalfDays
      chronoUnit0.addTo((ChronoLocalDate) hijrahDate0, 2653L);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17564()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Date date0 = simpleTimePeriod0.getStart();
      SimpleTimePeriod simpleTimePeriod1 = new SimpleTimePeriod(1824L, 1824L);
      Object object0 = xYSeries0.clone();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) integer0, (Number) integer0);
      XYDataItem xYDataItem1 = new XYDataItem((double) 1824L, 2532.87494);
      boolean boolean0 = simpleTimePeriod0.equals(xYDataItem1);
      XYDataItem xYDataItem2 = xYSeries0.addOrUpdate(Double.NEGATIVE_INFINITY, (double) 1824L);
      double double0 = 0.0;
      xYSeries0.add(0.0, 3642.2904260548, false);
      Integer integer1 = new Integer(305);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -2, Size: 3
      xYSeries0.addOrUpdate_orig(integer0, integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17435()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Date date0 = simpleTimePeriod0.getStart();
      xYSeries0.add(2532.87494, (-1746.2397), false);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(1.0, (Number) integer0);
      Number number0 = xYSeries0.getX(1);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      BigInteger bigInteger0 = BigInteger.ZERO;
      xYSeries0.updateByIndex(1, number0);
      XYDataItem xYDataItem0 = xYSeries1.addOrUpdate(169.406548038, 2916.130634157361);
      double double0 = 3837.23340861;
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries0);
      XYSeries xYSeries2 = new XYSeries(integer0);
      double double1 = (-2109.83228924246);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -3, Size: 3
      xYSeries1.addOrUpdate_orig(number0, bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17312()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Date date0 = simpleTimePeriod0.getStart();
      double double0 = (-1746.2397);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(1.0, (Number) integer0);
      Number number0 = xYSeries0.getX(0);
      Object object0 = xYSeries0.clone();
      BigInteger bigInteger0 = BigInteger.ZERO;
      xYSeries0.updateByIndex(0, number0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(169.406548038, 2916.130634157361);
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries0);
      XYSeries xYSeries1 = new XYSeries(integer0);
      xYSeries1.add((-2109.83228924246), 3837.23340861, false);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 2
      xYSeries0.addOrUpdate_orig(number0, bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15664()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Date date0 = simpleTimePeriod0.getStart();
      xYSeries0.add(2532.87494, (-1746.2397), false);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(1.0, (Number) integer0);
      Number number0 = xYSeries0.getX(1);
      Object object0 = new Object();
      boolean boolean0 = simpleTimePeriod0.equals(object0);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      XYDataItem xYDataItem0 = xYSeries1.addOrUpdate(Double.POSITIVE_INFINITY, 2292.43476434565);
      BigInteger bigInteger0 = BigInteger.ZERO;
      xYSeries0.updateByIndex(1, number0);
      XYSeries xYSeries2 = xYSeries0.createCopy(1, 1);
      double double0 = 1120.892943976814;
      double double1 = 1569.18;
      xYSeries2.add(1120.892943976814, 1569.18);
      boolean boolean1 = true;
      xYSeries2.add((-1.0), (-2078.5693925672704), true);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -2, Size: 2
      xYSeries0.addOrUpdate_orig(number0, bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15401()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      double double0 = 2532.87494;
      Date date0 = simpleTimePeriod0.getStart();
      xYSeries0.add(2532.87494, (-1746.2397), false);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(1.0, (Number) integer0);
      Number number0 = xYSeries0.getX(1);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      BigInteger bigInteger0 = BigInteger.ZERO;
      xYSeries0.updateByIndex(1, number0);
      XYDataItem xYDataItem0 = xYSeries1.addOrUpdate(169.406548038, 2916.130634157361);
      double double1 = 3837.23340861;
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries0);
      XYSeries xYSeries2 = new XYSeries(integer0);
      xYSeries2.add((-2109.83228924246), 3837.23340861, false);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -3, Size: 3
      xYSeries1.addOrUpdate_orig(number0, bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7828()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      SimpleTimePeriod simpleTimePeriod1 = new SimpleTimePeriod(0L, 1824L);
      Object object0 = xYSeries0.clone();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) integer0, (Number) integer0);
      boolean boolean0 = simpleTimePeriod1.equals((Object) null);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((double) 2, (double) 1824L);
      double double0 = 1110.4546210260482;
      xYSeries0.add(1110.4546210260482, 1110.4546210260482, false);
      Integer integer1 = new Integer(2);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 5
      xYSeries0.addOrUpdate_orig(integer0, integer1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7661()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Date date0 = simpleTimePeriod0.getStart();
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(1.0, (Number) integer0);
      Number number0 = xYSeries0.getX(0);
      Object object0 = xYSeries0.clone();
      BigInteger bigInteger0 = BigInteger.ZERO;
      xYSeries0.updateByIndex(0, number0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(169.406548038, 2916.130634157361);
      double double0 = 3837.23340861;
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries0);
      XYSeries xYSeries1 = new XYSeries(integer0);
      xYSeries1.add((-2109.83228924246), 3837.23340861, false);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 2
      xYSeries0.addOrUpdate_orig(number0, bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7402()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      SimpleTimePeriod simpleTimePeriod1 = new SimpleTimePeriod(0L, 1824L);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) integer0, (Number) integer0);
      boolean boolean0 = simpleTimePeriod1.equals((Object) null);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((double) 2, (double) 1824L);
      XYDataItem xYDataItem2 = xYSeries1.addOrUpdate((-2333.0), Double.NEGATIVE_INFINITY);
      boolean boolean1 = simpleTimePeriod0.equals((Object) null);
      XYSeries xYSeries2 = new XYSeries(integer0);
      XYSeries xYSeries3 = new XYSeries(simpleTimePeriod0, false, false);
      xYSeries3.add((-1.0), Double.NEGATIVE_INFINITY, true);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 4
      xYSeries0.addOrUpdate_orig(integer0, integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6061()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Date date0 = simpleTimePeriod0.getStart();
      xYSeries0.add(2532.87494, (-1746.2397), false);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(1.0, (Number) integer0);
      Number number0 = xYSeries0.getX(1);
      Object object0 = xYSeries0.clone();
      BigInteger bigInteger0 = BigInteger.ZERO;
      xYSeries0.updateByIndex(1, number0);
      XYSeries xYSeries1 = xYSeries0.createCopy(1, 1);
      XYDataItem xYDataItem0 = xYSeries1.addOrUpdate(169.406548038, 2916.130634157361);
      double double0 = 3837.23340861;
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries0);
      XYSeries xYSeries2 = new XYSeries(integer0);
      xYSeries2.add((-2109.83228924246), 3837.23340861, false);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -2, Size: 2
      xYSeries1.addOrUpdate_orig(number0, bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6041()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      long long0 = 1824L;
      SimpleTimePeriod simpleTimePeriod1 = new SimpleTimePeriod(0L, 1824L);
      Object object0 = xYSeries0.clone();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) integer0, (Number) integer0);
      boolean boolean0 = simpleTimePeriod1.equals((Object) null);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((double) 2, (double) 1824L);
      xYSeries0.add(1110.4546210260482, 1110.4546210260482, false);
      Integer integer1 = new Integer(2);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 5
      xYSeries0.addOrUpdate_orig(integer0, integer1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5484()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      Date date0 = simpleTimePeriod0.getStart();
      xYSeries0.add(2532.87494, (Number) integer0);
      BigInteger bigInteger0 = BigInteger.ONE;
      Integer integer1 = new Integer((-1687));
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((double) (-1687), (double) (-1687));
      xYSeries0.add(1110.4546210260482, 1110.4546210260482, false);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 3
      xYSeries0.addOrUpdate_orig(integer1, bigInteger0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4417()  throws Throwable  {
    try {
      MockDate mockDate0 = new MockDate();
      XYSeries xYSeries0 = new XYSeries("Null 'description' argument.", false, false);
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(371L, 2363L);
      Date date0 = simpleTimePeriod0.getStart();
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((double) 12L, 0.0);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((double) 12L, 0.0);
      xYSeries0.add(0.0, (double) 12L, false);
      Short short0 = new Short((short)1600);
      XYDataItem xYDataItem2 = xYSeries0.addOrUpdate_orig(short0, short0);
      xYSeries0.fireSeriesChanged();
      XYSeries xYSeries1 = new XYSeries(short0, true, true);
      XYDataItem xYDataItem3 = xYSeries1.addOrUpdate((Number) short0, (Number) short0);
      // Undeclared exception: org.jfree.data.general.SeriesException
      // X-value already exists.
      xYSeries0.add(0.0, (-1772.278537), false);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3157()  throws Throwable  {
    try {
      MockDate mockDate0 = new MockDate();
      XYSeries xYSeries0 = new XYSeries("Null 'description' argument.", false, false);
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod((-1159), 12L);
      Date date0 = simpleTimePeriod0.getStart();
      boolean boolean0 = simpleTimePeriod0.equals(mockDate0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((double) (-1159), (-1429.53149850282));
      xYSeries0.add(0.0, (double) (-1159), false);
      Short short0 = new Short((short) (-468));
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate_orig(short0, short0);
      XYDataItem xYDataItem2 = xYSeries0.addOrUpdate((Number) short0, (Number) short0);
      // Undeclared exception: org.jfree.data.general.SeriesException
      // X-value already exists.
      xYSeries0.add(0.0, (-1772.278537), true);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2458()  throws Throwable  {
    try {
      SimpleHistogramBin simpleHistogramBin0 = new SimpleHistogramBin(2.0, Double.POSITIVE_INFINITY, false, true);
      simpleHistogramBin0.setItemCount(25);
      FixedMillisecond fixedMillisecond0 = new FixedMillisecond(24L);
      XYSeries xYSeries0 = new XYSeries(fixedMillisecond0, false, false);
      xYSeries0.add((double) (-1949L), 1663.43984269, false);
      int int0 = xYSeries0.getItemCount();
      Long long0 = new Long(2L);
      xYSeries0.add((double) 25, (Number) long0);
      Object object0 = xYSeries0.clone();
      MockDate mockDate0 = new MockDate(25, (-1), 1);
      Instant instant0 = mockDate0.toInstant();
      Date date0 = Date.from(instant0);
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(date0, date0);
      Object object1 = xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(object1);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((double) (-1949L), (-1439.23));
      xYSeries0.add((Number) long0, (Number) long0, true);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 3, Size: 3
      xYSeries0.delete(3, 29);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1859()  throws Throwable  {
    try {
      XYDataItem xYDataItem0 = new XYDataItem((-2.147483648E9), 232.45237878661);
      XYSeries xYSeries0 = new XYSeries(xYDataItem0, true);
      XYSeries xYSeries1 = xYSeries0.createCopy(Integer.MAX_VALUE, Integer.MAX_VALUE);
      DefaultXYDataset defaultXYDataset0 = new DefaultXYDataset();
      xYSeries0.removeChangeListener(defaultXYDataset0);
      xYSeries1.fireSeriesChanged();
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((-2.147483648E9), 232.45237878661);
      Short short0 = new Short((short) (-629));
      // Undeclared exception: org.jfree.data.general.SeriesException
      // No observation for x = -629
      xYSeries1.update(short0, short0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16868()  throws Throwable  {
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
      XYDataItem xYDataItem0 = xYSeries1.addOrUpdate((double) 2, 0.0);
      boolean boolean0 = simpleTimePeriod0.equals((Object) null);
      XYDataItem xYDataItem1 = xYSeries1.addOrUpdate((-2141.22079214), (-1.7976931348623157E308));
      XYSeries xYSeries2 = (XYSeries)xYSeries0.clone();
      boolean boolean1 = xYSeries0.equals(xYSeries2);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -5, Size: 5
      xYSeries1.addOrUpdate_orig(number0, number0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16840()  throws Throwable  {
    try {
      Minute minute0 = new Minute();
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      XYSeries xYSeries0 = new XYSeries(integer0, true);
      xYSeries0.add((Number) 59, (Number) integer0);
      xYSeries0.add(0.0, (Number) 59);
      Integer integer1 = JLayeredPane.FRAME_CONTENT_LAYER;
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-3120.51), (-1.7976931348623157E308));
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      XYSeries xYSeries2 = (XYSeries)xYSeries1.clone();
      Minute minute1 = (Minute)minute0.previous();
      xYSeries2.add(0.0, (Number) 59, true);
      boolean boolean0 = xYSeries0.equals(xYSeries1);
      Float float0 = new Float(1.0F);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -3, Size: 3
      xYSeries0.addOrUpdate_orig(59, float0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16829()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYSeries xYSeries1 = xYSeries0.createCopy(2, 2);
      XYDataItem xYDataItem0 = xYSeries0.remove(2);
      boolean boolean0 = simpleTimePeriod0.equals(xYDataItem0);
      XYDataItem xYDataItem1 = xYSeries1.addOrUpdate((-2141.22079214), (-1.7976931348623157E308));
      XYSeries xYSeries2 = (XYSeries)xYSeries0.clone();
      xYSeries2.clear();
      boolean boolean1 = xYSeries0.equals(xYSeries2);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -2, Size: 2
      xYSeries1.addOrUpdate_orig(number0, number0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14802()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYSeries xYSeries1 = xYSeries0.createCopy(2, 2);
      XYDataItem xYDataItem0 = xYSeries0.remove(2);
      boolean boolean0 = simpleTimePeriod0.equals(xYDataItem0);
      double double0 = (-1.7976931348623157E308);
      XYDataItem xYDataItem1 = xYSeries1.addOrUpdate((-2141.22079214), (-1.7976931348623157E308));
      Object object0 = xYSeries0.clone();
      boolean boolean1 = xYSeries0.equals(object0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -2, Size: 2
      xYSeries1.addOrUpdate_orig(number0, number0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14758()  throws Throwable  {
    try {
      Minute minute0 = new Minute();
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      XYSeries xYSeries0 = new XYSeries(integer0, true);
      xYSeries0.add((Number) 59, (Number) integer0);
      xYSeries0.add(0.0, (Number) 59);
      Integer integer1 = JLayeredPane.FRAME_CONTENT_LAYER;
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-3120.51), (-1.7976931348623157E308));
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      XYSeries xYSeries2 = (XYSeries)xYSeries1.clone();
      xYSeries2.add(0.0, (Number) 59, true);
      boolean boolean0 = xYSeries0.equals(xYSeries1);
      Float float0 = new Float(1.0F);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -3, Size: 3
      xYSeries0.addOrUpdate_orig(59, float0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12979()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) integer0, (Number) integer0);
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries1);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((-1.0), 0.0);
      XYSeries xYSeries2 = (XYSeries)xYSeries1.clone();
      xYSeries2.add((Number) integer0, number0);
      boolean boolean1 = xYSeries1.equals(xYSeries2);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -3, Size: 4
      xYSeries1.addOrUpdate_orig(number0, number0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4928()  throws Throwable  {
    try {
      Minute minute0 = new Minute();
      MockDate mockDate0 = new MockDate();
      TimeZone timeZone0 = TimeZone.getTimeZone("TimeSeries.update(TimePeriod, Number):  period does not exist.");
      Minute minute1 = new Minute(mockDate0, timeZone0);
      XYSeries xYSeries0 = new XYSeries(minute1, false, false);
      Object object0 = xYSeries0.clone();
      MockDate mockDate1 = new MockDate();
      Integer integer0 = new Integer(59);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate_orig(0, 59);
      xYSeries0.fireSeriesChanged();
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((Number) 0, (Number) integer0);
      double double0 = 0.0;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      xYSeries0.delete((-173), 59);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4849()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) integer0, (Number) integer0);
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      XYSeries xYSeries1 = new XYSeries(integer0, false, false);
      XYDataItem xYDataItem1 = xYSeries1.addOrUpdate(1.5, 1.5);
      BigInteger bigInteger0 = BigInteger.TEN;
      int int0 = xYSeries0.indexOf(integer0);
      Float float0 = new Float(1.5);
      XYDataItem xYDataItem2 = xYSeries1.addOrUpdate((Number) float0, (Number) integer0);
      Object object0 = xYSeries0.clone();
      Object object1 = xYSeries1.clone();
      boolean boolean0 = xYSeries1.equals(object1);
      Integer integer1 = JLayeredPane.FRAME_CONTENT_LAYER;
      XYDataItem xYDataItem3 = xYSeries0.addOrUpdate((Number) bigInteger0, (Number) bigInteger0);
      XYDataItem xYDataItem4 = xYSeries1.addOrUpdate_orig(float0, bigInteger0);
      boolean boolean1 = xYSeries0.getAllowDuplicateXValues();
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      xYSeries1.remove((Number) integer1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1229()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.ONE;
      Integer integer0 = new Integer(2259);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer0);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((Number) bigInteger0, (Number) bigInteger0);
      xYSeries0.add(169.146, 0.0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -3, Size: 3
      xYSeries0.addOrUpdate_orig(integer0, integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test769()  throws Throwable  {
    try {
      Hour hour0 = new Hour();
      XYSeries xYSeries0 = new XYSeries(hour0, false, false);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) 23, (Number) 23);
      double[] doubleArray0 = new double[5];
      doubleArray0[0] = (double) 23;
      doubleArray0[1] = (double) 0;
      doubleArray0[2] = 1.0;
      doubleArray0[3] = (double) 23;
      doubleArray0[4] = (double) 0;
      String[] stringArray0 = new String[2];
      stringArray0[0] = "1cNV";
      stringArray0[1] = "`H,0";
      ChoiceFormat choiceFormat0 = null;
      choiceFormat0 = new ChoiceFormat(doubleArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test136()  throws Throwable  {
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
      double double0 = 1930.144463719549;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      xYSeries0.remove((Number) integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test82()  throws Throwable  {
    try {
      Second second0 = new Second();
      Date date0 = second0.getStart();
      XYSeries xYSeries0 = new XYSeries(second0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) 0, (Number) 59);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Null 'item' argument.
      xYSeries0.add((XYDataItem) null, false);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15842()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true, true);
      Integer integer0 = JLayeredPane.DEFAULT_LAYER;
      double double0 = 1.0;
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(1.0, Double.POSITIVE_INFINITY);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((Number) integer0, (Number) integer0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 2
      xYSeries0.addOrUpdate_orig(integer0, integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13413()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      Integer integer0 = JLayeredPane.PALETTE_LAYER;
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      int int0 = (-184);
      MockDate mockDate0 = new MockDate((-184), (-184), (-184), 527, 527);
      XYSeries xYSeries0 = new XYSeries(integer0, true, true);
      Integer integer1 = JLayeredPane.DEFAULT_LAYER;
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(1.0, (-1.0));
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((Number) integer1, (Number) integer0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 2
      xYSeries0.addOrUpdate_orig(integer1, integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12419()  throws Throwable  {
    try {
      Year year0 = new Year(32);
      XYSeries xYSeries0 = new XYSeries(year0);
      boolean boolean0 = xYSeries0.getAutoSort();
      xYSeries0.add((double) (-9999), (double) 32);
      TimeZone timeZone0 = TimeZone.getDefault();
      XYSeries xYSeries1 = new XYSeries(year0, true, true);
      Integer integer0 = JLayeredPane.DEFAULT_LAYER;
      XYDataItem xYDataItem0 = xYSeries1.addOrUpdate((-1.0), 639.060853211526);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((Number) 9999, (Number) 9999);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -2, Size: 2
      xYSeries0.addOrUpdate_orig(9999, 9999);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9129()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      Integer integer0 = JLayeredPane.PALETTE_LAYER;
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      int int0 = (-184);
      int int1 = 527;
      MockDate mockDate0 = new MockDate((-184), (-184), (-184), 527, 527);
      XYSeries xYSeries0 = new XYSeries(integer0, true, true);
      Integer integer1 = JLayeredPane.DEFAULT_LAYER;
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(1.0, (-1.0));
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((Number) integer1, (Number) integer0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 2
      xYSeries0.addOrUpdate_orig(integer1, integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9530()  throws Throwable  {
    try {
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      XYSeries xYSeries0 = new XYSeries(integer0, true, false);
      xYSeries0.add(2.0, 2208.3936699972);
      Integer integer1 = JLayeredPane.DRAG_LAYER;
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate_orig(integer1, integer0);
      Integer integer2 = new Integer(5);
      Short short0 = new Short((short)395);
      Short short1 = new Short((short)273);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate_orig(short0, short1);
      Integer integer3 = JLayeredPane.MODAL_LAYER;
      XYDataItem xYDataItem2 = xYSeries0.addOrUpdate((Number) integer1, (Number) integer3);
      xYSeries0.delete(390, 5);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 0, Size: 0
      xYSeries0.setMaximumItemCount((-2827));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8876()  throws Throwable  {
    try {
      Integer integer0 = JLayeredPane.PALETTE_LAYER;
      Integer integer1 = JLayeredPane.FRAME_CONTENT_LAYER;
      XYSeries xYSeries0 = new XYSeries(integer1, false, false);
      xYSeries0.add(2107.01779, 2107.01779);
      XYSeries xYSeries1 = new XYSeries(integer1, false, false);
      xYSeries0.add(2.0, 2.0);
      Integer integer2 = JLayeredPane.DRAG_LAYER;
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, integer1);
      Integer integer3 = new Integer(5);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate_orig(integer0, integer2);
      XYDataItem xYDataItem2 = xYSeries0.addOrUpdate((Number) integer2, (Number) integer0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 200, Size: 4
      xYSeries0.getY(200);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10925()  throws Throwable  {
    try {
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      XYSeries xYSeries0 = new XYSeries(integer0, false, false);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) integer0, (Number) integer0);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((Number) integer0, (Number) integer0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Null 'item' argument.
      xYSeries0.add((XYDataItem) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1977()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      BigInteger bigInteger0 = BigInteger.ONE;
      Integer integer0 = new Integer(0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((double) 0, Double.POSITIVE_INFINITY);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      int int0 = xYSeries0.indexOf(integer0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 1, Size: 1
      xYSeries0.getY(1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1824()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      Integer integer0 = JLayeredPane.PALETTE_LAYER;
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      MockDate mockDate0 = new MockDate((-184), (-184), (-184), 527, 527);
      XYSeries xYSeries0 = new XYSeries(integer0, true, true);
      Integer integer1 = JLayeredPane.DEFAULT_LAYER;
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate(1.0, (-1.0));
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((Number) integer1, (Number) integer0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1, Size: 2
      xYSeries0.addOrUpdate_orig(integer1, integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1751()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.DRAG_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYSeries xYSeries1 = xYSeries0.createCopy(2, 2);
      xYSeries0.setKey(integer0);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      int int1 = xYSeries0.indexOf(integer0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 243, Size: 1
      xYSeries1.getY(243);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test997()  throws Throwable  {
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
      XYSeries xYSeries1 = new XYSeries(simpleTimePeriod0, false, false);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      xYSeries1.remove((-2527));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5968()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add((double) 2, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      xYSeries0.setMaximumItemCount(2);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -3, Size: 3
      xYSeries1.addOrUpdate_orig(number0, integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2684()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      Date date0 = simpleTimePeriod0.getStart();
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      boolean boolean0 = simpleTimePeriod0.equals(xYSeries1);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((-1.0), 0.0);
      xYSeries0.setMaximumItemCount(2);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -3, Size: 3
      xYSeries1.addOrUpdate_orig(number0, integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2510()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate((Number) integer0, (Number) integer0);
      boolean boolean0 = simpleTimePeriod0.equals((Object) null);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add(0.0, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      XYSeries xYSeries1 = (XYSeries)xYSeries0.clone();
      boolean boolean1 = simpleTimePeriod0.equals(xYSeries1);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((-1.0), 0.0);
      xYSeries0.setMaximumItemCount(3);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -3, Size: 4
      xYSeries1.addOrUpdate_orig(number0, integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9028()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      CategoryTableXYDataset categoryTableXYDataset0 = new CategoryTableXYDataset();
      XYSeries xYSeries1 = new XYSeries(integer0, false, false);
      xYSeries1.add((Number) integer0, (Number) integer0, false);
      XYSeries xYSeries2 = new XYSeries(simpleTimePeriod0, true, true);
      TaskSeriesCollection taskSeriesCollection0 = new TaskSeriesCollection();
      boolean boolean0 = xYSeries2.isEmpty();
      DefaultTableXYDataset defaultTableXYDataset0 = new DefaultTableXYDataset();
      XYDatasetTableModel xYDatasetTableModel0 = new XYDatasetTableModel(categoryTableXYDataset0);
      boolean boolean1 = simpleTimePeriod0.equals(categoryTableXYDataset0);
      XYDataItem xYDataItem0 = xYSeries1.addOrUpdate((-1667.9426531), (-2398.038471));
      CategoryTableXYDataset categoryTableXYDataset1 = new CategoryTableXYDataset();
      xYSeries0.fireSeriesChanged();
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate(0.0, 0.0);
      Integer integer1 = JLayeredPane.POPUP_LAYER;
      XYDataItem xYDataItem2 = xYSeries1.addOrUpdate_orig(integer1, integer1);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 154, Size: 0
      xYSeries2.getY(154);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2957()  throws Throwable  {
    try {
      Second second0 = new Second();
      Class<Object> class0 = Object.class;
      SpreadsheetDate spreadsheetDate0 = new SpreadsheetDate(921);
      Date date0 = spreadsheetDate0.toDate();
      boolean boolean0 = spreadsheetDate0.equals(date0);
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(921, "");
      RegularTimePeriod regularTimePeriod0 = RegularTimePeriod.createInstance(class0, date0, simpleTimeZone0);
      Integer integer0 = new Integer(1);
      XYSeries xYSeries0 = new XYSeries(date0, true, false);
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate_orig(1, 1);
      XYDataItem xYDataItem1 = xYSeries0.addOrUpdate((Number) 1, (Number) 0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 3, Size: 1
      xYSeries0.getDataItem(3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1723()  throws Throwable  {
    try {
      SimpleTimePeriod simpleTimePeriod0 = new SimpleTimePeriod(4L, 4L);
      XYSeries xYSeries0 = new XYSeries(simpleTimePeriod0, true);
      Integer integer0 = JLayeredPane.FRAME_CONTENT_LAYER;
      xYSeries0.add((double) 4L, (Number) integer0);
      xYSeries0.add((-1303.0), 1336.113415183913, true);
      int int0 = xYSeries0.getItemCount();
      xYSeries0.add((double) 2, (Number) integer0);
      Number number0 = xYSeries0.getX(2);
      Object object0 = xYSeries0.clone();
      XYDataItem xYDataItem0 = xYSeries0.addOrUpdate_orig(integer0, number0);
      boolean boolean0 = simpleTimePeriod0.equals((Object) null);
      XYSeries xYSeries1 = new XYSeries(simpleTimePeriod0, false, false);
      double double0 = 2422.4590046742;
      XYDataItem xYDataItem1 = xYSeries1.addOrUpdate(407.4194154, 2422.4590046742);
      XYSeries xYSeries2 = null;
      xYSeries2 = new XYSeries((Comparable) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}