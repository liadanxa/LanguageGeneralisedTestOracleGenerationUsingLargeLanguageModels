// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.io.StringWriter;
import java.lang.System;
import java.nio.CharBuffer;
import java.nio.charset.Charset;
import java.text.ChoiceFormat;
import java.text.DateFormat;
import java.text.DateFormatSymbols;
import java.text.DecimalFormat;
import java.text.DecimalFormatSymbols;
import java.text.FieldPosition;
import java.text.Format;
import java.text.NumberFormat;
import java.text.ParsePosition;
import java.time.Clock;
import java.time.Instant;
import java.time.OffsetTime;
import java.time.ZoneId;
import java.time.ZoneOffset;
import java.time.ZonedDateTime;
import java.time.zone.ZoneRules;
import java.util.Calendar;
import java.util.Collection;
import java.util.Date;
import java.util.GregorianCalendar;
import java.util.LinkedHashSet;
import java.util.LinkedList;
import java.util.List;
import java.util.Locale;
import java.util.Set;
import java.util.SimpleTimeZone;
import java.util.TimeZone;
import org.apache.commons.lang.time.FastDateFormat;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.evosuite.runtime.mock.java.text.MockSimpleDateFormat;
import org.evosuite.runtime.mock.java.time.MockClock;
import org.evosuite.runtime.mock.java.time.MockInstant;
import org.evosuite.runtime.mock.java.time.MockOffsetTime;
import org.evosuite.runtime.mock.java.time.MockZonedDateTime;
import org.evosuite.runtime.mock.java.time.chrono.MockMinguoDate;
import org.evosuite.runtime.mock.java.util.MockCalendar;
import org.evosuite.runtime.mock.java.util.MockDate;
import org.evosuite.runtime.mock.java.util.MockGregorianCalendar;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;
import sun.util.calendar.ZoneInfo;


public class FailingTests {

public void test78()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 48
      FastDateFormat.getDateInstance(48);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance_original(3);
      TimeZone timeZone0 = null;
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      LinkedList<Locale> linkedList1 = new LinkedList<Locale>();
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.REJECT_EXTENDED_RANGES;
      List<Locale> list0 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) linkedList1, locale_FilteringMode0);
      Locale locale0 = Locale.lookup(linkedList0, list0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 41
      FastDateFormat.getDateInstance(41, (TimeZone) null, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      TimeZone timeZone0 = fastDateFormat0.getTimeZone();
      String string0 = fastDateFormat0.toString();
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      LinkedList<Locale> linkedList1 = new LinkedList<Locale>();
      Locale locale0 = Locale.lookup(linkedList0, linkedList1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 1745
      FastDateFormat.getDateInstance(1745, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2()  throws Throwable  {
    try {
      Locale locale0 = Locale.CHINESE;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -620
      FastDateFormat.getDateInstance((-620), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1924()  throws Throwable  {
    try {
      Locale locale0 = Locale.JAPANESE;
      Locale locale1 = Locale.forLanguageTag("defects4j.instrumentation.enabled");
      String string0 = locale1.getDisplayVariant(locale0);
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      LinkedList<Locale> linkedList1 = new LinkedList<Locale>();
      boolean boolean0 = linkedList1.add(locale1);
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.AUTOSELECT_FILTERING;
      List<Locale> list0 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) linkedList1, locale_FilteringMode0);
      List<Locale> list1 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) list0);
      List<Locale> list2 = Locale.filter((List<Locale.LanguageRange>) linkedList0, (Collection<Locale>) list1);
      Locale locale2 = Locale.lookup(linkedList0, list2);
      Locale locale3 = Locale.PRC;
      String string1 = locale3.getDisplayCountry(locale1);
      String string2 = locale0.getDisplayVariant(locale3);
      FastDateFormat fastDateFormat0 = FastDateFormat.getTimeInstance(0, locale0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getTimeInstance(1, locale0);
      boolean boolean1 = fastDateFormat0.getTimeZoneOverridesCalendar();
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(0, locale1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -2546
      FastDateFormat.getDateInstance((-2546));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2204()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(3);
      FastDateFormat fastDateFormat1 = FastDateFormat.getTimeInstance(1);
      Locale locale0 = Locale.CHINESE;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(0, locale0);
      boolean boolean0 = fastDateFormat2.getTimeZoneOverridesCalendar();
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateInstance_original(3);
      ZoneOffset zoneOffset0 = ZoneOffset.MIN;
      TimeZone timeZone0 = TimeZone.getTimeZone((ZoneId) zoneOffset0);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(timeZone0);
      TimeZone timeZone1 = TimeZone.getDefault();
      Locale locale1 = Locale.JAPANESE;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 252
      FastDateFormat.getDateInstance(252, timeZone0, locale1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2124()  throws Throwable  {
    try {
      int int0 = 0;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getTimeInstance(1);
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat();
      TimeZone timeZone0 = mockSimpleDateFormat0.getTimeZone();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -521
      FastDateFormat.getDateInstance((-521), timeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test636()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -890
      FastDateFormat.getDateInstance((-890));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2344()  throws Throwable  {
    try {
      Locale locale0 = Locale.ITALIAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0, locale0);
      Object object0 = fastDateFormat0.clone();
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(108, "_mhx?qV$");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -2256
      FastDateFormat.getDateInstance((-2256), (TimeZone) simpleTimeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1362()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREA;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -9
      FastDateFormat.getDateInstance((-9), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1191()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -15
      FastDateFormat.getDateInstance((-15));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test603()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -954
      FastDateFormat.getDateInstance((-954));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1467()  throws Throwable  {
    try {
      int int0 = (-890);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -890
      FastDateFormat.getDateInstance((-890));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test40()  throws Throwable  {
    try {
      int int0 = (-954);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -954
      FastDateFormat.getDateInstance((-954));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test84()  throws Throwable  {
    try {
      int int0 = 2505;
      Locale locale0 = Locale.KOREAN;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 2505
      FastDateFormat.getDateInstance(2505, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test62_dup1()  throws Throwable  {
    try {
      String string0 = "";
      TimeZone timeZone0 = TimeZone.getTimeZone("");
      String string1 = timeZone0.getDisplayName();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 680
      FastDateFormat.getDateInstance(680, timeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16()  throws Throwable  {
    try {
      int int0 = (-889);
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale0 = Locale.GERMAN;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -889
      FastDateFormat.getDateInstance((-889), timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14()  throws Throwable  {
    try {
      int int0 = (-366);
      Locale locale0 = Locale.JAPANESE;
      Locale locale1 = Locale.ITALIAN;
      String string0 = locale0.getDisplayName(locale1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -366
      FastDateFormat.getDateInstance((-366), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1021()  throws Throwable  {
    try {
      Locale locale0 = null;
      TimeZone timeZone0 = null;
      String string0 = "{qlNW}";
      Locale locale1 = new Locale("{qlNW}", "{qlNW}");
      String[] stringArray0 = Locale.getISOLanguages();
      Locale locale2 = locale1.stripExtensions();
      String string1 = locale2.getExtension('h');
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 91
      FastDateFormat.getDateInstance(91, (TimeZone) null, locale2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test92()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      MockDate mockDate0 = new MockDate();
      String string0 = fastDateFormat0.format((Date) mockDate0);
      boolean boolean0 = fastDateFormat0.getTimeZoneOverridesCalendar();
      boolean boolean1 = fastDateFormat0.getTimeZoneOverridesCalendar();
      Locale locale0 = Locale.KOREAN;
      Locale locale1 = locale0.stripExtensions();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 3, locale0);
      TimeZone timeZone0 = TimeZone.getTimeZone("Friday, February 14, 2014");
      FastDateFormat fastDateFormat2 = FastDateFormat.getInstance("", timeZone0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 5567
      FastDateFormat.getDateInstance(5567, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test76()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -429
      FastDateFormat.getDateInstance((-429), timeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test42()  throws Throwable  {
    try {
      Locale locale0 = Locale.FRANCE;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 2648
      FastDateFormat.getDateInstance(2648, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12()  throws Throwable  {
    try {
      TimeZone timeZone0 = null;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 1353
      FastDateFormat.getDateInstance(1353, (TimeZone) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test56()  throws Throwable  {
    try {
      int int0 = (-3715);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -3715
      FastDateFormat.getDateInstance((-3715));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24()  throws Throwable  {
    try {
      int int0 = (-228);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -228
      FastDateFormat.getDateInstance((-228));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup1()  throws Throwable  {
    try {
      int int0 = 456;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 456
      FastDateFormat.getDateInstance(456);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3010()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(2, 2);
      Locale locale0 = Locale.ENGLISH;
      String string0 = locale0.getDisplayLanguage();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 0, locale0);
      ParsePosition parsePosition0 = new ParsePosition(0);
      Object object0 = fastDateFormat1.clone();
      String string1 = "d MMM yyyy HH:mm:ss";
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "d MMM yyyy HH:mm:ss");
      String string2 = "g^su+tlP|6GI";
      int int0 = 901;
      SimpleTimeZone simpleTimeZone1 = new SimpleTimeZone(94, "English");
      String string3 = "";
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -346
      FastDateFormat.getDateInstance((-346));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2337()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(2, 2);
      Locale locale0 = Locale.ENGLISH;
      String string0 = locale0.getDisplayLanguage();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 0, locale0);
      ParsePosition parsePosition0 = new ParsePosition(0);
      Object object0 = fastDateFormat0.parseObject("English", parsePosition0);
      String string1 = "g^su+tlP|6GI";
      String string2 = "d MMM yyyy HH:mm:ss";
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "d MMM yyyy HH:mm:ss");
      String string3 = "M#6";
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1586
      FastDateFormat.getDateInstance((-1586));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2950()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(2, 2);
      Locale locale0 = Locale.ENGLISH;
      String string0 = locale0.getDisplayLanguage();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 0, locale0);
      ParsePosition parsePosition0 = new ParsePosition(0);
      Object object0 = fastDateFormat0.parseObject("English", parsePosition0);
      String string1 = "g^su+tlP|6GI";
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "d MMM yyyy HH:mm:ss");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1586
      FastDateFormat.getDateInstance((-1586));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3361()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(2, 2);
      Locale locale0 = Locale.ENGLISH;
      String string0 = locale0.getDisplayLanguage();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 0, locale0);
      ParsePosition parsePosition0 = new ParsePosition(0);
      Object object0 = fastDateFormat1.clone();
      String string1 = "g^su+tlP|6GI";
      String string2 = "d MMM yyyy HH:mm:ss";
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "d MMM yyyy HH:mm:ss");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1586
      FastDateFormat.getDateInstance((-1586));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4331()  throws Throwable  {
    try {
      Locale locale0 = Locale.CHINA;
      StringWriter stringWriter0 = new StringWriter();
      StringBuffer stringBuffer0 = stringWriter0.getBuffer();
      StringBuffer stringBuffer1 = stringBuffer0.append(948L);
      StringBuffer stringBuffer2 = stringBuffer0.append('9');
      int int0 = 0;
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(0, (-469), (-1), 0, 8);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1
      FastDateFormat.getDateInstance((-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1752()  throws Throwable  {
    try {
      Locale locale0 = Locale.CHINA;
      StringWriter stringWriter0 = new StringWriter();
      StringBuffer stringBuffer0 = stringWriter0.getBuffer();
      StringBuffer stringBuffer1 = stringBuffer0.append('9');
      int int0 = 0;
      int int1 = (-1);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(0, (-455), (-1), 0, 8);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1
      FastDateFormat.getDateInstance((-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3560()  throws Throwable  {
    try {
      Locale locale0 = Locale.CHINA;
      StringWriter stringWriter0 = new StringWriter();
      StringBuffer stringBuffer0 = stringWriter0.getBuffer();
      StringBuffer stringBuffer1 = stringBuffer0.append('9');
      int int0 = 0;
      TimeZone timeZone0 = TimeZone.getTimeZone("sLI4-\"520'Q-,|x=|");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 2602
      FastDateFormat.getDateInstance(2602, timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3182()  throws Throwable  {
    try {
      Locale locale0 = Locale.US;
      String string0 = locale0.getDisplayCountry();
      Locale locale1 = Locale.ROOT;
      String string1 = locale0.getDisplayCountry(locale1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 3179
      FastDateFormat.getDateInstance(3179, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4145()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -553
      FastDateFormat.getDateInstance((-553));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4265()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(2, 2);
      Locale locale0 = Locale.ENGLISH;
      String string0 = locale0.getDisplayLanguage();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(2, 0, locale0);
      Object object0 = fastDateFormat1.clone();
      String string1 = "d MMM yyyy HH:mm:ss";
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1586
      FastDateFormat.getDateInstance((-1586));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3102()  throws Throwable  {
    try {
      Locale locale0 = Locale.US;
      String string0 = locale0.getDisplayCountry();
      Locale locale1 = Locale.ROOT;
      String string1 = locale0.getDisplayCountry(locale1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -2337
      FastDateFormat.getDateInstance((-2337), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4311()  throws Throwable  {
    try {
      Locale locale0 = Locale.CHINA;
      StringWriter stringWriter0 = new StringWriter();
      Locale.setDefault(locale0);
      StringBuffer stringBuffer0 = stringWriter0.getBuffer();
      StringBuffer stringBuffer1 = stringBuffer0.append('9');
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(0, (-455), (-1), 0, 8);
      Locale locale1 = Locale.US;
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance("yyyy'\u5E74'M'\u6708'd'\u65E5' EEEE ah:mm", locale1);
      List list0 = fastDateFormat0.parsePattern();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1
      FastDateFormat.getDateInstance((-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2204_dup1()  throws Throwable  {
    try {
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat();
      Locale locale0 = Locale.FRENCH;
      Locale locale1 = Locale.TRADITIONAL_CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(1239, "KBR4B4gEOarcH! ");
      Locale locale2 = Locale.FRENCH;
      String string0 = locale1.getDisplayName();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 122
      FastDateFormat.getDateInstance(122, (TimeZone) simpleTimeZone0, locale2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1776()  throws Throwable  {
    try {
      int int0 = (-1832);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1832
      FastDateFormat.getDateInstance((-1832));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test902()  throws Throwable  {
    try {
      ZoneOffset zoneOffset0 = ZoneOffset.MAX;
      TimeZone timeZone0 = TimeZone.getTimeZone((ZoneId) zoneOffset0);
      ZoneOffset zoneOffset1 = ZoneOffset.MAX;
      ZoneOffset zoneOffset2 = ZoneOffset.MAX;
      ZoneRules zoneRules0 = zoneOffset2.getRules();
      ZoneRules zoneRules1 = zoneOffset2.getRules();
      TimeZone timeZone1 = TimeZone.getTimeZone((ZoneId) zoneOffset1);
      Locale locale0 = Locale.CHINA;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 92
      FastDateFormat.getDateInstance(92, timeZone1, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test46()  throws Throwable  {
    try {
      int int0 = (-1);
      Locale locale0 = Locale.CHINESE;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1
      FastDateFormat.getDateInstance((-1), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10()  throws Throwable  {
    try {
      int int0 = (-372);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -372
      FastDateFormat.getDateInstance((-372));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4968()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1129
      FastDateFormat.getDateInstance((-1129));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3791()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0);
      StringBuffer stringBuffer0 = new StringBuffer();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1496
      FastDateFormat.getDateInstance((-1496));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4771()  throws Throwable  {
    try {
      Locale locale0 = Locale.PRC;
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      LinkedHashSet<String> linkedHashSet0 = new LinkedHashSet<String>();
      List<String> list0 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) linkedHashSet0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -2005
      FastDateFormat.getDateInstance((-2005), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5075()  throws Throwable  {
    try {
      StringBuffer stringBuffer0 = new StringBuffer();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1
      FastDateFormat.getDateInstance((-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5007()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(2, 2);
      Locale locale0 = fastDateFormat0.getLocale();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 92
      FastDateFormat.getDateInstance(92);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3268()  throws Throwable  {
    try {
      Locale locale0 = Locale.PRC;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -2005
      FastDateFormat.getDateInstance((-2005), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3747()  throws Throwable  {
    try {
      Locale locale0 = Locale.ENGLISH;
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      Set<String> set0 = locale0.getUnicodeLocaleKeys();
      List<String> list0 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) set0);
      TimeZone timeZone0 = TimeZone.getTimeZone("!WJlr't!jVUI2ccG~");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 100
      FastDateFormat.getDateInstance(100, timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2526()  throws Throwable  {
    try {
      int int0 = 9;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 9
      FastDateFormat.getDateInstance(9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2335()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0);
      Object object0 = fastDateFormat0.clone();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      List list0 = fastDateFormat0.parsePattern();
      StringWriter stringWriter0 = new StringWriter();
      StringBuffer stringBuffer0 = stringWriter0.getBuffer();
      Locale locale0 = Locale.TRADITIONAL_CHINESE;
      FastDateFormat fastDateFormat2 = FastDateFormat.getInstance("MMMM d, yyyy h:mm:ss a", locale0);
      Locale locale1 = locale0.stripExtensions();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 90
      FastDateFormat.getDateInstance(90, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2149()  throws Throwable  {
    try {
      int int0 = 48;
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat();
      TimeZone timeZone0 = mockSimpleDateFormat0.getTimeZone();
      TimeZone timeZone1 = mockSimpleDateFormat0.getTimeZone();
      Locale locale0 = null;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 48
      FastDateFormat.getDateInstance(48, timeZone0, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1479()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      Locale locale0 = Locale.UK;
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(3, 1);
      Locale locale1 = Locale.CANADA_FRENCH;
      Locale locale2 = Locale.ITALY;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 57
      FastDateFormat.getDateInstance(57, locale2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10_dup1()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      Locale locale0 = Locale.KOREAN;
      Set<String> set0 = locale0.getUnicodeLocaleKeys();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(2, locale0);
      FastDateFormat fastDateFormat2 = FastDateFormat.getInstance("");
      TimeZone timeZone0 = TimeZone.getDefault();
      FastDateFormat fastDateFormat3 = FastDateFormat.getTimeInstance(0, timeZone0);
      List list0 = fastDateFormat0.parsePattern();
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar();
      Date date0 = mockGregorianCalendar0.getGregorianChange();
      ChoiceFormat choiceFormat0 = new ChoiceFormat("");
      MockDate mockDate0 = new MockDate(0L);
      StringBuffer stringBuffer0 = new StringBuffer("j5dd/MlhK{_1");
      StringBuffer stringBuffer1 = fastDateFormat2.applyRules(mockGregorianCalendar0, stringBuffer0);
      FieldPosition fieldPosition0 = new FieldPosition((Format.Field) null);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Cannot format given Object as a Number
      choiceFormat0.format((Object) mockDate0, stringBuffer1, fieldPosition0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4()  throws Throwable  {
    try {
      Locale locale0 = Locale.CANADA;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 1171
      FastDateFormat.getDateInstance(1171, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getTimeZone("dtdMr");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 2099
      FastDateFormat.getDateInstance(2099, timeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test4()  throws Throwable  {
    try {
      Locale locale0 = Locale.CANADA;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 1171
      FastDateFormat.getDateInstance(1171, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup2()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getTimeZone("dtdMr");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 2099
      FastDateFormat.getDateInstance(2099, timeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test184()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale0 = Locale.ITALIAN;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 996
      FastDateFormat.getDateInstance(996, timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test395()  throws Throwable  {
    try {
      int int0 = 5043;
      String string0 = "";
      TimeZone timeZone0 = TimeZone.getTimeZone("");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 5043
      FastDateFormat.getDateInstance(5043, timeZone0, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test48_dup1()  throws Throwable  {
    try {
      int int0 = (-355);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -355
      FastDateFormat.getDateInstance((-355));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4_dup1()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getTimeZone("");
      Locale locale0 = null;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 5043
      FastDateFormat.getDateInstance(5043, timeZone0, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1158_dup1()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      String string0 = "The validated collection contains an element not of type ";
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(3);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 1478
      FastDateFormat.getDateInstance(1478);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test60_dup1()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale0 = Locale.CANADA;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, timeZone0, locale0);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(timeZone0);
      StringBuffer stringBuffer0 = new StringBuffer("");
      StringBuffer stringBuffer1 = fastDateFormat0.format((Calendar) mockGregorianCalendar0, stringBuffer0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 982
      FastDateFormat.getDateInstance(982);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test88()  throws Throwable  {
    try {
      Locale locale0 = Locale.forLanguageTag("{m? .9-84uw");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 1636
      FastDateFormat.getDateInstance(1636, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test56()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance_original(0);
      long long0 = 0L;
      double[] doubleArray0 = new double[4];
      doubleArray0[0] = (double) 0L;
      doubleArray0[1] = 3220.22720231372;
      doubleArray0[2] = 984.2099184;
      doubleArray0[3] = (double) 1;
      String[] stringArray0 = new String[9];
      stringArray0[0] = "";
      stringArray0[1] = "org.apache.commons.lang.time.FastDateFormat$TimeZoneNameRule";
      stringArray0[2] = "ea*H!CsCFHlOZ";
      stringArray0[3] = "";
      stringArray0[4] = "org.apache.commons.lang.time.FastDateFormat$TextField";
      stringArray0[5] = "";
      String string0 = "vi|7?;EnBk";
      stringArray0[6] = "vi|7?;EnBk";
      stringArray0[7] = "hL6*VF+@LvL";
      stringArray0[8] = "_:NkS?p";
      ChoiceFormat choiceFormat0 = null;
      choiceFormat0 = new ChoiceFormat(doubleArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test26()  throws Throwable  {
    try {
      TimeZone timeZone0 = null;
      Locale locale0 = Locale.FRENCH;
      FastDateFormat fastDateFormat0 = FastDateFormat.getTimeInstance(0, (TimeZone) null, locale0);
      String string0 = "h:2U'6FDn";
      MockSimpleDateFormat mockSimpleDateFormat0 = null;
      mockSimpleDateFormat0 = new MockSimpleDateFormat("h:2U'6FDn");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test24()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 1376
      FastDateFormat.getDateTimeInstance_original(3182, 1376);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test12()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      int int0 = 0;
      int int1 = 0;
      String string0 = "";
      int int2 = 1;
      SimpleTimeZone simpleTimeZone0 = null;
      simpleTimeZone0 = new SimpleTimeZone(0, "", 563, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test706()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 31
      FastDateFormat.getDateTimeInstance(0, 31);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test8()  throws Throwable  {
    try {
      int int0 = 31;
      Locale locale0 = Locale.forLanguageTag("4*2");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 31
      FastDateFormat.getDateTimeInstance(31, 31, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test6()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, (TimeZone) null);
      Locale locale0 = Locale.CHINA;
      FastDateFormat fastDateFormat1 = FastDateFormat.getTimeInstance(0, (TimeZone) null, locale0);
      ParsePosition parsePosition0 = new ParsePosition(0);
      Object object0 = fastDateFormat1.parseObject("org.apache.commons.lang.time.FastDateFormat$TwentyFourHourField", parsePosition0);
      fastDateFormat0.init();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 214
      FastDateFormat.getDateInstance(214);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test90()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 1279
      FastDateFormat.getDateInstance(1279, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2()  throws Throwable  {
    try {
      int int0 = 0;
      TimeZone timeZone0 = TimeZone.getDefault();
      TimeZone timeZone1 = TimeZone.getDefault();
      Locale locale0 = Locale.CHINA;
      String string0 = timeZone0.getDisplayName(locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 2078
      FastDateFormat.getDateTimeInstance(2078, 0, timeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test96()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      ZoneId zoneId0 = timeZone0.toZoneId();
      TimeZone timeZone1 = TimeZone.getTimeZone(zoneId0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 1594
      FastDateFormat.getDateTimeInstance((-4350), 1594, timeZone1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test6()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, (TimeZone) null);
      Locale locale0 = Locale.CHINA;
      FastDateFormat fastDateFormat1 = FastDateFormat.getTimeInstance(0, (TimeZone) null, locale0);
      ParsePosition parsePosition0 = new ParsePosition(0);
      Object object0 = fastDateFormat1.parseObject("org.apache.commons.lang.time.FastDateFormat$TwentyFourHourField", parsePosition0);
      fastDateFormat0.init();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 214
      FastDateFormat.getDateInstance(214);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test90_dup1()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 1279
      FastDateFormat.getDateInstance(1279, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3785()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 119
      FastDateFormat.getDateInstance(119);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3564()  throws Throwable  {
    try {
      Locale locale0 = Locale.US;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 78
      FastDateFormat.getDateInstance(78, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2472()  throws Throwable  {
    try {
      Locale locale0 = Locale.CANADA;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 102
      FastDateFormat.getDateInstance(102, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3510()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      String string0 = fastDateFormat0.toString();
      ParsePosition parsePosition0 = new ParsePosition(40);
      parsePosition0.setIndex(3);
      parsePosition0.setErrorIndex(0);
      TimeZone timeZone0 = null;
      Locale locale0 = new Locale("(f2b_c@");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 40
      FastDateFormat.getDateInstance(40, (TimeZone) null, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1998()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREA;
      ZoneOffset zoneOffset0 = ZoneOffset.ofTotalSeconds(0);
      TimeZone timeZone0 = TimeZone.getTimeZone((ZoneId) zoneOffset0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -14
      FastDateFormat.getDateInstance((-14), timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3903()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 4
      FastDateFormat.getDateInstance(4, (TimeZone) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1735()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREA;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -14
      FastDateFormat.getDateInstance((-14), (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2333()  throws Throwable  {
    try {
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(1, " _{BNC56,[)?c");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1338
      FastDateFormat.getDateTimeInstance((-1338), (-1338), (TimeZone) simpleTimeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3316()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREA;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      StringBuffer stringBuffer0 = new StringBuffer();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 97
      FastDateFormat.getDateTimeInstance(97, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3026()  throws Throwable  {
    try {
      int int0 = 668;
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat();
      TimeZone timeZone0 = mockSimpleDateFormat0.getTimeZone();
      Locale locale0 = Locale.ENGLISH;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 668
      FastDateFormat.getDateTimeInstance((-1), 668, timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2042()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -24
      FastDateFormat.getDateInstance_original((-24));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2956()  throws Throwable  {
    try {
      ParsePosition parsePosition0 = new ParsePosition(40);
      TimeZone timeZone0 = null;
      String string0 = "(f2b_c@";
      Locale locale0 = new Locale("(f2b_c@");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 40
      FastDateFormat.getDateInstance(40, (TimeZone) null, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1614()  throws Throwable  {
    try {
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat();
      TimeZone timeZone0 = mockSimpleDateFormat0.getTimeZone();
      Locale locale0 = Locale.ENGLISH;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1404
      FastDateFormat.getDateTimeInstance(0, (-1404), timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2082()  throws Throwable  {
    try {
      Locale locale0 = Locale.CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      StringBuffer stringBuffer0 = new StringBuffer();
      String string0 = "w yJ JPI^e$b2!";
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 3600000
      FastDateFormat.getDateTimeInstance(0, 3600000);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3663()  throws Throwable  {
    try {
      Locale locale0 = Locale.CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      StringBuffer stringBuffer0 = new StringBuffer();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 0);
      FieldPosition fieldPosition0 = new FieldPosition((-4137));
      ParsePosition parsePosition0 = new ParsePosition(3);
      Object object0 = fastDateFormat1.parseObject("w ye JP^e$b2!", parsePosition0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Unknown class: <null>
      fastDateFormat0.format((Object) null, stringBuffer0, fieldPosition0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3600()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -24
      FastDateFormat.getDateInstance((-24));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1408()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      Locale.LanguageRange locale_LanguageRange0 = linkedList0.pollLast();
      Locale locale0 = Locale.KOREAN;
      Set<String> set0 = locale0.getUnicodeLocaleKeys();
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.AUTOSELECT_FILTERING;
      List<String> list0 = Locale.filterTags((List<Locale.LanguageRange>) linkedList0, (Collection<String>) set0, locale_FilteringMode0);
      int int0 = 90;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 90
      FastDateFormat.getDateTimeInstance(3, 90, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3516()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      Locale locale0 = Locale.GERMAN;
      String string0 = locale0.getDisplayCountry();
      boolean boolean0 = locale0.hasExtensions();
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0, locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1
      FastDateFormat.getDateTimeInstance(2, (-1), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3649()  throws Throwable  {
    try {
      StringBuffer stringBuffer0 = new StringBuffer();
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 1);
      Locale locale0 = Locale.KOREA;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 2334
      FastDateFormat.getDateInstance(2334, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2811()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      Locale locale0 = Locale.GERMAN;
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0, locale0);
      StringBuffer stringBuffer0 = new StringBuffer();
      String string0 = "w yJ JPI^e$b2!";
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -643
      FastDateFormat.getDateTimeInstance((-3763), (-643));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2810()  throws Throwable  {
    try {
      int int0 = 0;
      Locale locale0 = Locale.KOREAN;
      ParsePosition parsePosition0 = new ParsePosition(3);
      parsePosition0.setIndex(0);
      parsePosition0.setIndex(0);
      TimeZone timeZone0 = TimeZone.getDefault();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 100
      FastDateFormat.getDateTimeInstance((-1829), 100, timeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3433()  throws Throwable  {
    try {
      Locale locale0 = Locale.ITALY;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0, locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 95
      FastDateFormat.getDateInstance(95);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2733()  throws Throwable  {
    try {
      Locale locale0 = Locale.KOREAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      StringBuffer stringBuffer0 = new StringBuffer();
      String string0 = "?E";
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 3600000
      FastDateFormat.getDateTimeInstance(3600000, 3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2972()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -24
      FastDateFormat.getDateTimeInstance((-24), (-24));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3885()  throws Throwable  {
    try {
      Locale locale0 = Locale.GERMAN;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, locale0);
      StringBuffer stringBuffer0 = new StringBuffer();
      String string0 = "?E";
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 3600000
      FastDateFormat.getDateTimeInstance(3600000, 3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3447()  throws Throwable  {
    try {
      Locale locale0 = Locale.ROOT;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 1858
      FastDateFormat.getDateTimeInstance(865, 1858);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2884()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0, (Locale) null);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance_original(1, 2);
      // Declared exception: java.text.ParseException
      // Format.parseObject(String) failed
      fastDateFormat1.parseObject("org.apache.commons.lang.Validate");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2612()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      Locale locale0 = Locale.CHINA;
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance("", locale0);
      String string0 = "\"6NEo(9";
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance_original(0);
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateInstance(3);
      ParsePosition parsePosition0 = new ParsePosition(0);
      parsePosition0.setErrorIndex((-3782));
      parsePosition0.setErrorIndex(3);
      Object object0 = fastDateFormat0.parseObject("\"6NEo(9", parsePosition0);
      Locale locale1 = Locale.forLanguageTag("|k4Y8?gO5<4mI3k");
      String string1 = fastDateFormat1.format((-607L));
      DateFormatSymbols dateFormatSymbols0 = new DateFormatSymbols();
      MockSimpleDateFormat mockSimpleDateFormat0 = new MockSimpleDateFormat("$", dateFormatSymbols0);
      TimeZone timeZone0 = mockSimpleDateFormat0.getTimeZone();
      Locale locale2 = Locale.ROOT;
      FastDateFormat fastDateFormat4 = FastDateFormat.getDateTimeInstance(2, 0, timeZone0, locale2);
      SimpleTimeZone simpleTimeZone0 = null;
      simpleTimeZone0 = new SimpleTimeZone(0, "$", 0, 1000, 1, 3, (-3115), 3, 0, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2017()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      ParsePosition parsePosition0 = new ParsePosition((-2480));
      ParsePosition parsePosition1 = new ParsePosition(0);
      parsePosition1.setErrorIndex(2);
      parsePosition1.setIndex(94);
      parsePosition1.setIndex(1);
      Object object0 = fastDateFormat0.parseObject("+LA/", parsePosition0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 79
      FastDateFormat.getDateTimeInstance_original(68, 79);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1947()  throws Throwable  {
    try {
      int int0 = 0;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      String string0 = fastDateFormat0.toString();
      Locale locale0 = new Locale("(f2b_c@");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 40
      FastDateFormat.getDateTimeInstance(40, 2, (TimeZone) null, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1913()  throws Throwable  {
    try {
      Locale locale0 = Locale.ROOT;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      int[] intArray0 = new int[8];
      intArray0[0] = 95;
      intArray0[1] = (-1586);
      intArray0[2] = 1;
      intArray0[3] = 0;
      intArray0[4] = 2;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 95
      fastDateFormat0.parseToken("d3|m22erwh}o4$", intArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2956()  throws Throwable  {
    try {
      ParsePosition parsePosition0 = new ParsePosition(40);
      TimeZone timeZone0 = null;
      String string0 = "(f2b_c@";
      Locale locale0 = new Locale("(f2b_c@");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 40
      FastDateFormat.getDateInstance(40, (TimeZone) null, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3600()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -24
      FastDateFormat.getDateInstance((-24));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3649()  throws Throwable  {
    try {
      StringBuffer stringBuffer0 = new StringBuffer();
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 1);
      Locale locale0 = Locale.KOREA;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 2334
      FastDateFormat.getDateInstance(2334, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3433()  throws Throwable  {
    try {
      Locale locale0 = Locale.ITALY;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0, locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 95
      FastDateFormat.getDateInstance(95);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1674()  throws Throwable  {
    try {
      int int0 = 0;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      String string0 = "QU+;GU";
      String string1 = fastDateFormat0.toString();
      ParsePosition parsePosition0 = new ParsePosition(40);
      parsePosition0.setIndex(3);
      parsePosition0.setErrorIndex(0);
      TimeZone timeZone0 = null;
      String string2 = "(f2b_c@";
      Locale locale0 = new Locale("(f2b_c@");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 40
      FastDateFormat.getDateInstance(40, (TimeZone) null, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test853()  throws Throwable  {
    try {
      StringBuffer stringBuffer0 = new StringBuffer();
      FieldPosition fieldPosition0 = new FieldPosition(1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 72
      FastDateFormat.getDateInstance(72);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test739()  throws Throwable  {
    try {
      int int0 = 0;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      String string0 = "QU+;GU";
      String string1 = fastDateFormat0.toString();
      ParsePosition parsePosition0 = new ParsePosition(40);
      parsePosition0.setIndex(3);
      TimeZone timeZone0 = null;
      String string2 = "(f2b_c@";
      Locale locale0 = new Locale("(f2b_c@");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 40
      FastDateFormat.getDateInstance(40, (TimeZone) null, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getInstance();
      Locale locale0 = Locale.CHINA;
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance("", locale0);
      String string0 = "\"6NEo(9";
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -865
      FastDateFormat.getDateInstance((-865), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30()  throws Throwable  {
    try {
      int int0 = (-2794);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -2794
      FastDateFormat.getDateInstance((-2794));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14_dup1()  throws Throwable  {
    try {
      Locale locale0 = null;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -891
      FastDateFormat.getDateInstance((-891), (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2829()  throws Throwable  {
    try {
      Locale locale0 = null;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, (Locale) null);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      List list0 = fastDateFormat1.parsePattern();
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 2, (TimeZone) null, (Locale) null);
      FastDateFormat fastDateFormat3 = FastDateFormat.getInstance();
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar((-763), 2382, 13, 0, 1);
      String string0 = fastDateFormat1.format((Calendar) mockGregorianCalendar0);
      TimeZone timeZone0 = fastDateFormat0.getTimeZone();
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(1, "Rr23H9{#n");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Illegal pattern component: p
      FastDateFormat.getInstance("p+]0`B", (TimeZone) simpleTimeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2229()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, (Locale) null);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance_original(1);
      List list0 = fastDateFormat1.parsePattern();
      TimeZone timeZone0 = null;
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateTimeInstance(2, 2, (TimeZone) null, (Locale) null);
      FastDateFormat fastDateFormat4 = FastDateFormat.getInstance();
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(0, (-822), 3, 0, 1);
      String string0 = ")a8_%$+O7V%";
      ChoiceFormat choiceFormat0 = new ChoiceFormat(")a8_%$+O7V%");
      // Declared exception: java.text.ParseException
      // Format.parseObject(String) failed
      fastDateFormat3.parseObject(")a8_%$+O7V%");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1738()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, (Locale) null);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      List list0 = fastDateFormat1.parsePattern();
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 2, (TimeZone) null, (Locale) null);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(0, (-822), 3, (-8), 1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 145
      FastDateFormat.getDateTimeInstance(3186, 145);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2046()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance_original(0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance();
      int int0 = (-1772);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(2, (-2265), (-1772), (-10), 3, 1271);
      Date date0 = mockGregorianCalendar0.getGregorianChange();
      String string0 = fastDateFormat0.format(date0);
      int int1 = 4339;
      int[] intArray0 = new int[5];
      intArray0[0] = 3;
      intArray0[1] = 2;
      intArray0[2] = 2;
      intArray0[3] = 2;
      intArray0[4] = 3;
      String string1 = fastDateFormat1.parseToken("Friday, October 15, 1582", intArray0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 87
      FastDateFormat.getDateTimeInstance_original(87, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1248()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance_original(0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance();
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(2, (-2265), (-1772), (-10), 3, 1271);
      Date date0 = mockGregorianCalendar0.getGregorianChange();
      String string0 = fastDateFormat0.format(date0);
      int int0 = 4339;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 87
      FastDateFormat.getDateTimeInstance_original(87, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1389()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -6663
      FastDateFormat.getDateTimeInstance(0, (-6663));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2424()  throws Throwable  {
    try {
      int int0 = (-2331);
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale0 = Locale.ENGLISH;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -2331
      FastDateFormat.getDateInstance((-2331), timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2643()  throws Throwable  {
    try {
      Locale locale0 = null;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, (Locale) null);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 1);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      TimeZone.getTimeZone((String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1859()  throws Throwable  {
    try {
      Locale locale0 = Locale.ROOT;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1555
      FastDateFormat.getDateTimeInstance(0, (-1555), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1167()  throws Throwable  {
    try {
      int int0 = (-24);
      Locale locale0 = Locale.SIMPLIFIED_CHINESE;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -24
      FastDateFormat.getDateInstance((-24), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1344()  throws Throwable  {
    try {
      int int0 = (-1555);
      Locale locale0 = Locale.ROOT;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1555
      FastDateFormat.getDateTimeInstance(0, (-1555), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2727()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale0 = Locale.KOREA;
      Locale locale1 = Locale.GERMAN;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -2331
      FastDateFormat.getDateInstance((-2331), locale1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2665()  throws Throwable  {
    try {
      Locale locale0 = Locale.PRC;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0);
      int[] intArray0 = new int[6];
      intArray0[1] = 1;
      intArray0[2] = 1;
      int int0 = (-1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1
      FastDateFormat.getDateInstance((-1), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2586()  throws Throwable  {
    try {
      Locale locale0 = Locale.ENGLISH;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0);
      Object object0 = locale0.clone();
      int int0 = fastDateFormat0.getMaxLengthEstimate();
      Locale locale1 = fastDateFormat0.getLocale();
      Locale locale2 = Locale.ROOT;
      String string0 = locale0.toLanguageTag();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 20
      FastDateFormat.getDateTimeInstance(20, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2331()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(0, 0);
      Locale locale0 = Locale.ENGLISH;
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance_original(2);
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(1);
      Object object0 = fastDateFormat0.clone();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1244
      FastDateFormat.getDateTimeInstance((-1244), 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1311()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -518
      FastDateFormat.getDateTimeInstance(12, (-518));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1496()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale0 = Locale.KOREA;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -2331
      FastDateFormat.getDateInstance((-2331), timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2260()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      boolean boolean0 = fastDateFormat0.equals((Object) null);
      Locale locale0 = Locale.JAPAN;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 11
      FastDateFormat.getDateTimeInstance((-1919), 11, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2570()  throws Throwable  {
    try {
      Locale locale0 = null;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 16
      FastDateFormat.getDateTimeInstance(1, 16, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2857()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(0);
      boolean boolean0 = fastDateFormat0.equals((Object) null);
      Locale locale0 = Locale.ENGLISH;
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(3, 0, locale0);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 101
      FastDateFormat.getDateTimeInstance(1, 101);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2102()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance_original(0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance();
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(2, (-2265), (-1772), (-10), 3, 1271);
      MockDate mockDate0 = new MockDate(2075L);
      boolean boolean0 = mockGregorianCalendar0.after(mockDate0);
      Date date0 = mockGregorianCalendar0.getGregorianChange();
      String string0 = fastDateFormat0.format(date0);
      int int0 = 4339;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 87
      FastDateFormat.getDateTimeInstance_original(87, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2813()  throws Throwable  {
    try {
      MockDate mockDate0 = new MockDate(0, 0, 0, 0, (-774));
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance_original(0, 0);
      // Declared exception: java.text.ParseException
      // Format.parseObject(String) failed
      fastDateFormat0.parseObject("n_q@d>? behc:V0&");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2080()  throws Throwable  {
    try {
      Locale locale0 = Locale.PRC;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0);
      int[] intArray0 = new int[6];
      intArray0[0] = 2;
      intArray0[1] = 1;
      intArray0[2] = 1;
      int int0 = (-1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1
      FastDateFormat.getDateInstance((-1), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1662()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, (Locale) null);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      List list0 = fastDateFormat1.parsePattern();
      TimeZone timeZone0 = null;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 2, (TimeZone) null, (Locale) null);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 1092
      FastDateFormat.getTimeInstance(1092, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1661()  throws Throwable  {
    try {
      int int0 = 382;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 382
      FastDateFormat.getDateInstance(382);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1483()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, (Locale) null);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      List list0 = fastDateFormat1.parsePattern();
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 2, (TimeZone) null, (Locale) null);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 1092
      FastDateFormat.getTimeInstance(1092, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1469()  throws Throwable  {
    try {
      Locale locale0 = Locale.PRC;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0);
      int[] intArray0 = new int[6];
      intArray0[0] = 2;
      intArray0[1] = 1;
      intArray0[2] = 1;
      intArray0[3] = 1;
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance("");
      TimeZone timeZone0 = null;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -762
      FastDateFormat.getDateTimeInstance((-762), 3, (TimeZone) null, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1468()  throws Throwable  {
    try {
      Locale locale0 = Locale.PRC;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0);
      int[] intArray0 = new int[6];
      intArray0[0] = 2;
      intArray0[1] = 1;
      intArray0[2] = 1;
      String string0 = fastDateFormat0.parseToken("EEEE, MMMM d, yyyy h:mm:ss a z", intArray0);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateTimeInstance(0, 1);
      TimeZone timeZone0 = TimeZone.getTimeZone("EEEE, MMMM d, yyyy h:mm:ss a z");
      MockDate mockDate0 = new MockDate(2);
      boolean boolean0 = timeZone0.inDaylightTime(mockDate0);
      FastDateFormat fastDateFormat2 = FastDateFormat.getInstance("HH:mm' Uhr 'z", timeZone0);
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateTimeInstance(1, 3);
      int int0 = fastDateFormat2.getMaxLengthEstimate();
      FastDateFormat fastDateFormat4 = FastDateFormat.getDateTimeInstance(3, 1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style -1
      FastDateFormat.getTimeInstance((-1), (TimeZone) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1018()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance_original(0);
      String string0 = "";
      String string1 = "";
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone(0, "");
      Locale locale0 = Locale.TAIWAN;
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance("", (TimeZone) simpleTimeZone0, locale0);
      Locale locale1 = fastDateFormat0.getLocale();
      String string2 = locale0.toLanguageTag();
      int int0 = fastDateFormat1.getMaxLengthEstimate();
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance_original(1, 1);
      ZoneOffset zoneOffset0 = ZoneOffset.MIN;
      ZoneId zoneId0 = zoneOffset0.normalized();
      ZoneId zoneId1 = zoneId0.normalized();
      TimeZone timeZone0 = TimeZone.getTimeZone(zoneId0);
      Locale locale2 = locale1.stripExtensions();
      FastDateFormat fastDateFormat3 = FastDateFormat.getDateInstance(2, timeZone0, locale2);
      DecimalFormat decimalFormat0 = new DecimalFormat();
      TimeZone timeZone1 = TimeZone.getDefault();
      FastDateFormat fastDateFormat4 = FastDateFormat.getTimeInstance(0, timeZone1);
      Calendar calendar0 = MockCalendar.getInstance();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "");
      StringBuffer stringBuffer1 = fastDateFormat4.format(calendar0, stringBuffer0);
      Format.Field format_Field0 = null;
      FieldPosition fieldPosition0 = new FieldPosition((Format.Field) null);
      StringBuffer stringBuffer2 = decimalFormat0.format((long) 0, stringBuffer1, fieldPosition0);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      stringBuffer0.insert(251, 'O');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1005()  throws Throwable  {
    try {
      Locale locale0 = Locale.ENGLISH;
      int int0 = 1;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0);
      int int1 = fastDateFormat0.getMaxLengthEstimate();
      Locale locale1 = fastDateFormat0.getLocale();
      String string0 = locale1.getDisplayScript();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 4882
      FastDateFormat.getDateInstance(4882, locale1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test981()  throws Throwable  {
    try {
      Locale locale0 = Locale.SIMPLIFIED_CHINESE;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0);
      String string0 = "";
      int[] intArray0 = new int[6];
      intArray0[4] = 2;
      intArray0[1] = 1;
      intArray0[2] = 1;
      intArray0[4] = 1;
      FastDateFormat fastDateFormat1 = FastDateFormat.getInstance("");
      TimeZone timeZone0 = null;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateInstance(1, (TimeZone) null);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal time style 3904
      FastDateFormat.getDateTimeInstance_original(0, 3904);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test978()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, (Locale) null);
      FastDateFormat fastDateFormat1 = FastDateFormat.getDateInstance(0);
      List list0 = fastDateFormat1.parsePattern();
      TimeZone timeZone0 = null;
      FastDateFormat fastDateFormat2 = FastDateFormat.getDateTimeInstance(2, 2, (TimeZone) null, (Locale) null);
      MockGregorianCalendar mockGregorianCalendar0 = new MockGregorianCalendar(0, (-822), 3, 0, 1);
      String string0 = ")a8_%$+O7V%";
      ChoiceFormat choiceFormat0 = new ChoiceFormat(")a8_%$+O7V%");
      StringBuffer stringBuffer0 = new StringBuffer(1);
      int int0 = 0;
      ParsePosition parsePosition0 = new ParsePosition(0);
      Object object0 = fastDateFormat1.parseObject("", parsePosition0);
      FieldPosition fieldPosition0 = new FieldPosition((Format.Field) null, 2035);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Cannot format given Object as a Number
      choiceFormat0.format((Object) mockGregorianCalendar0, stringBuffer0, fieldPosition0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test640()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, (Locale) null);
      TimeZone timeZone0 = TimeZone.getDefault();
      SimpleTimeZone simpleTimeZone0 = null;
      simpleTimeZone0 = new SimpleTimeZone(701, "", 13, 118, 3765, 2, (-1), (-1735), 13, 2209, 2, (-4967), 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test382()  throws Throwable  {
    try {
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateTimeInstance(1, 1, (Locale) null);
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale0 = Locale.ITALIAN;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Illegal pattern component: X
      FastDateFormat.getInstance("Xo}", timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2424()  throws Throwable  {
    try {
      int int0 = (-2331);
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale0 = Locale.ENGLISH;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -2331
      FastDateFormat.getDateInstance((-2331), timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1167()  throws Throwable  {
    try {
      int int0 = (-24);
      Locale locale0 = Locale.SIMPLIFIED_CHINESE;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -24
      FastDateFormat.getDateInstance((-24), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2727()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale0 = Locale.KOREA;
      Locale locale1 = Locale.GERMAN;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -2331
      FastDateFormat.getDateInstance((-2331), locale1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2665()  throws Throwable  {
    try {
      Locale locale0 = Locale.PRC;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0);
      int[] intArray0 = new int[6];
      intArray0[1] = 1;
      intArray0[2] = 1;
      int int0 = (-1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1
      FastDateFormat.getDateInstance((-1), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1496()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale0 = Locale.KOREA;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -2331
      FastDateFormat.getDateInstance((-2331), timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2080()  throws Throwable  {
    try {
      Locale locale0 = Locale.PRC;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0);
      int[] intArray0 = new int[6];
      intArray0[0] = 2;
      intArray0[1] = 1;
      intArray0[2] = 1;
      int int0 = (-1);
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -1
      FastDateFormat.getDateInstance((-1), locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1661()  throws Throwable  {
    try {
      int int0 = 382;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 382
      FastDateFormat.getDateInstance(382);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1005()  throws Throwable  {
    try {
      Locale locale0 = Locale.ENGLISH;
      int int0 = 1;
      FastDateFormat fastDateFormat0 = FastDateFormat.getDateInstance(1, locale0);
      int int1 = fastDateFormat0.getMaxLengthEstimate();
      Locale locale1 = fastDateFormat0.getLocale();
      String string0 = locale1.getDisplayScript();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 4882
      FastDateFormat.getDateInstance(4882, locale1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test38()  throws Throwable  {
    try {
      Locale locale0 = Locale.TAIWAN;
      Set<Character> set0 = locale0.getExtensionKeys();
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 1672
      FastDateFormat.getDateInstance(1672, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30_dup1()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 381
      FastDateFormat.getDateInstance(381);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test58()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getDefault();
      Locale locale0 = Locale.ENGLISH;
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -2331
      FastDateFormat.getDateInstance((-2331), timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2842()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -2134
      FastDateFormat.getDateInstance((-2134));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test58_dup1()  throws Throwable  {
    try {
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 141
      FastDateFormat.getDateInstance(141);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32_dup1()  throws Throwable  {
    try {
      TimeZone timeZone0 = TimeZone.getTimeZone("");
      Locale locale0 = new Locale("");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style 5
      FastDateFormat.getDateInstance(5, timeZone0, locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test98()  throws Throwable  {
    try {
      int int0 = (-695);
      String string0 = "";
      SimpleTimeZone simpleTimeZone0 = new SimpleTimeZone((-695), "");
      // Undeclared exception: java.lang.IllegalArgumentException
      // Illegal date style -695
      FastDateFormat.getDateInstance((-695), (TimeZone) simpleTimeZone0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}