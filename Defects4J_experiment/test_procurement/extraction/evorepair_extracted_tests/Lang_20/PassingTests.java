// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.io.StringWriter;
import java.lang.System;
import java.nio.Buffer;
import java.nio.CharBuffer;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Collection;
import java.util.Comparator;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Iterator;
import java.util.LinkedHashSet;
import java.util.LinkedList;
import java.util.List;
import java.util.ListIterator;
import java.util.Locale;
import java.util.PriorityQueue;
import java.util.ServiceLoader;
import java.util.Set;
import java.util.SortedSet;
import java.util.Spliterator;
import java.util.Stack;
import java.util.TreeSet;
import java.util.Vector;
import java.util.function.Consumer;
import java.util.function.Predicate;
import java.util.stream.Stream;
import org.apache.commons.lang3.StringUtils;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class PassingTests {

public void test2379()  throws Throwable  {
    try {
      String string0 = StringUtils.trimToEmpty("IllegalAccessException occurred");
      int int0 = StringUtils.indexOfDifference((CharSequence) "IllegalAccessException occurred", (CharSequence) "IllegalAccessException occurred");
      Object[] objectArray0 = new Object[2];
      objectArray0[1] = (Object) "IllegalAccessException occurred";
      String string1 = StringUtils.join(objectArray0, "Minimum abbreviation width with offset is 7");
      int int1 = StringUtils.indexOf((CharSequence) "IllegalAccessException occurred", (-1));
      String[] stringArray0 = StringUtils.splitPreserveAllTokens("Minimum abbreviation width with offset is 7IllegalAccessException occurred", "IllegalAccessException occurred", 1013);
      CharBuffer[] charBufferArray0 = new CharBuffer[9];
      char[] charArray0 = new char[6];
      charArray0[0] = 't';
      charArray0[1] = 'y';
      charArray0[2] = 'x';
      charArray0[3] = '~';
      charArray0[4] = '/';
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap(charArray0, 1013, (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1533()  throws Throwable  {
    try {
      String string0 = StringUtils.trimToEmpty("IllegalAccessException occurred");
      int int0 = StringUtils.indexOfDifference((CharSequence) "IllegalAccessException occurred", (CharSequence) "IllegalAccessException occurred");
      Object[] objectArray0 = new Object[2];
      objectArray0[1] = (Object) "IllegalAccessException occurred";
      String string1 = StringUtils.join(objectArray0, "Minimum abbreviation width with offset is 7");
      int int1 = StringUtils.indexOf((CharSequence) "IllegalAccessException occurred", (-1));
      String[] stringArray0 = StringUtils.splitPreserveAllTokens("Minimum abbreviation width with offset is 7IllegalAccessException occurred", "IllegalAccessException occurred", 1013);
      CharBuffer[] charBufferArray0 = new CharBuffer[9];
      char[] charArray0 = new char[6];
      char char0 = 't';
      charArray0[0] = 't';
      char char1 = 'y';
      charArray0[1] = 'y';
      char char2 = 'x';
      charArray0[2] = 'x';
      charArray0[3] = '~';
      char char3 = '/';
      charArray0[4] = '/';
      char char4 = 'L';
      charArray0[5] = 'L';
      int int2 = (-1);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap(charArray0, 1013, (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test592()  throws Throwable  {
    try {
      String string0 = StringUtils.chomp("");
      int int0 = StringUtils.indexOfIgnoreCase((CharSequence) "", (CharSequence) "", 0);
      Object[] objectArray0 = new Object[2];
      objectArray0[0] = (Object) "";
      Object object0 = new Object();
      objectArray0[1] = object0;
      String string1 = StringUtils.join(objectArray0, "Array and element cannot both be null");
      String string2 = "T=?w*Iz ~QYbv|b";
      String string3 = StringUtils.rightPad("T=?w*Iz ~QYbv|b", (-1312), "B*VBh");
      String string4 = StringUtils.right("T=?w*Iz ~QYbv|b", 2924);
      String string5 = StringUtils.remove("T=?w*Iz ~QYbv|b", "B*VBh");
      String string6 = ", Length: 0";
      String string7 = StringUtils.trimToEmpty(", Length: 0");
      CharBuffer charBuffer0 = CharBuffer.wrap((CharSequence) "");
      Buffer buffer0 = charBuffer0.mark();
      char char0 = ';';
      // Undeclared exception: java.nio.ReadOnlyBufferException
      // no message in exception (getMessage() returned null)
      charBuffer0.put(';');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34()  throws Throwable  {
    try {
      String string0 = StringUtils.chomp("");
      int int0 = StringUtils.indexOfIgnoreCase((CharSequence) "", (CharSequence) "", 0);
      Object[] objectArray0 = new Object[2];
      objectArray0[0] = (Object) "";
      Object object0 = new Object();
      objectArray0[1] = object0;
      String string1 = StringUtils.join(objectArray0, "Array and element cannot both be null");
      String string2 = StringUtils.rightPad("T=?w*Iz ~QYbv|b", (-1312), "B*VBh");
      String string3 = StringUtils.right("T=?w*Iz ~QYbv|b", 2924);
      String string4 = StringUtils.remove("T=?w*Iz ~QYbv|b", "B*VBh");
      String string5 = ", Length: 0";
      String string6 = StringUtils.trimToEmpty(", Length: 0");
      CharBuffer charBuffer0 = CharBuffer.wrap((CharSequence) "");
      Buffer buffer0 = charBuffer0.mark();
      char char0 = ';';
      // Undeclared exception: java.nio.ReadOnlyBufferException
      // no message in exception (getMessage() returned null)
      charBuffer0.put(';');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test607()  throws Throwable  {
    try {
      String string0 = "\\u000";
      String[] stringArray0 = StringUtils.splitByWholeSeparator(string0, "mtbHl");
      boolean boolean0 = StringUtils.isAlpha("mtbHl");
      String string1 = StringUtils.join((Object[]) stringArray0, string0, 2616, 2616);
      Stack<CharBuffer> stack0 = new Stack<CharBuffer>();
      CharBuffer charBuffer0 = CharBuffer.allocate(0);
      CharBuffer charBuffer1 = CharBuffer.wrap((CharSequence) "");
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap((char[]) null, 3, 2616);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test503()  throws Throwable  {
    try {
      Locale.FilteringMode[] locale_FilteringModeArray0 = new Locale.FilteringMode[1];
      String string0 = StringUtils.replaceChars("org.apache.commons.lang3.StringUtils", 'q', 'T');
      boolean boolean0 = StringUtils.isAlpha("org.apache.commons.lang3.StringUtils");
      String string1 = StringUtils.join((Object[]) locale_FilteringModeArray0, "org.apache.commons.lang3.StringUtils", 0, 0);
      String string2 = StringUtils.left("^m:?76d0Ba", 0);
      Stack<CharBuffer> stack0 = new Stack<CharBuffer>();
      CharBuffer charBuffer0 = CharBuffer.allocate(0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      charBuffer0.get(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test92()  throws Throwable  {
    try {
      char char0 = 'k';
      String string0 = StringUtils.reverseDelimited(" in an array of ", 'k');
      boolean boolean0 = StringUtils.isAlphaSpace(" in an array of ");
      int int0 = StringUtils.indexOfAnyBut((CharSequence) " in an array of ", (CharSequence) " in an array of ");
      String string1 = StringUtils.substring(" in an array of ", 13);
      ArrayDeque<Locale.FilteringMode> arrayDeque0 = new ArrayDeque<Locale.FilteringMode>();
      boolean boolean1 = arrayDeque0.remove((Object) "of ");
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.EXTENDED_FILTERING;
      boolean boolean2 = arrayDeque0.add(locale_FilteringMode0);
      Iterator<Locale.FilteringMode> iterator0 = arrayDeque0.iterator();
      boolean boolean3 = arrayDeque0.remove((Object) "of ");
      String string2 = "normalize";
      String string3 = StringUtils.join(iterator0, "normalize");
      String[] stringArray0 = StringUtils.splitByCharacterType("& J[]:05;g$G6nu");
      boolean boolean4 = arrayDeque0.offer(locale_FilteringMode0);
      int int1 = StringUtils.length("normalize");
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap((CharSequence) null, (-95), (-95));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test86()  throws Throwable  {
    try {
      Locale.FilteringMode[] locale_FilteringModeArray0 = new Locale.FilteringMode[1];
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.AUTOSELECT_FILTERING;
      locale_FilteringModeArray0[0] = locale_FilteringMode0;
      String string0 = StringUtils.join(locale_FilteringModeArray0);
      int int0 = 958;
      String string1 = StringUtils.repeat("AUTOSELECT_FILTERING", 958);
      ArrayList<CharBuffer> arrayList0 = new ArrayList<CharBuffer>();
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 958
      arrayList0.listIterator(958);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test52()  throws Throwable  {
    try {
      String string0 = "kRmS)fc(]Y]EKi|";
      String string1 = StringUtils.mid("kRmS)fc(]Y]EKi|", 577, 577);
      String string2 = StringUtils.capitalize("");
      String string3 = "";
      boolean boolean0 = StringUtils.containsNone((CharSequence) "", "");
      Object[] objectArray0 = new Object[2];
      objectArray0[0] = (Object) "";
      objectArray0[1] = (Object) "";
      String string4 = StringUtils.join(objectArray0);
      boolean boolean1 = StringUtils.isNotEmpty("");
      int int0 = (-2658);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Threshold must not be negative
      StringUtils.getLevenshteinDistance((CharSequence) "", (CharSequence) "", (-2658));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1149()  throws Throwable  {
    try {
      CharSequence charSequence0 = null;
      int int0 = StringUtils.countMatches((CharSequence) null, (CharSequence) null);
      Stack<Locale.Category> stack0 = new Stack<Locale.Category>();
      ListIterator<Locale.Category> listIterator0 = stack0.listIterator();
      String string0 = StringUtils.join((Iterator<?>) listIterator0, "9qR~Ha1D");
      int int1 = StringUtils.indexOfAny((CharSequence) "", "defects4j.instrumentation.enabled");
      boolean boolean0 = StringUtils.containsIgnoreCase("", "");
      Object[] objectArray0 = new Object[4];
      objectArray0[0] = (Object) null;
      objectArray0[1] = (Object) stack0;
      Locale.Category locale_Category0 = Locale.Category.DISPLAY;
      boolean boolean1 = stack0.add(locale_Category0);
      objectArray0[2] = (Object) "9qR~Ha1D";
      objectArray0[3] = (Object) "";
      String string1 = StringUtils.join(objectArray0, "");
      int int2 = StringUtils.indexOfDifference((CharSequence) "", (CharSequence) "");
      boolean boolean2 = StringUtils.isBlank("9qR~Ha1D");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Minimum abbreviation width is 4
      StringUtils.abbreviate("", (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test381()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToNull("#");
      Locale.Category locale_Category0 = Locale.Category.DISPLAY;
      Stack<Locale.Category> stack0 = new Stack<Locale.Category>();
      boolean boolean0 = stack0.add(locale_Category0);
      Object[] objectArray0 = new Object[1];
      Object object0 = new Object();
      objectArray0[0] = object0;
      String string1 = StringUtils.join(objectArray0, "#");
      Locale locale0 = Locale.ROOT;
      Locale locale1 = locale0.stripExtensions();
      String string2 = StringUtils.lowerCase("}C", locale1);
      int int0 = StringUtils.indexOfDifference((CharSequence) "}

public void test871()  throws Throwable  {
    try {
      String string0 = StringUtils.abbreviate((String) null, (-3696), (-3696));
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) null;
      objectArray0[2] = (Object) null;
      objectArray0[3] = (Object) null;
      Object object0 = new Object();
      objectArray0[4] = object0;
      objectArray0[5] = (Object) null;
      String string1 = StringUtils.join(objectArray0);
      String string2 = StringUtils.repeat('W', 65);
      String string3 = StringUtils.normalizeSpace("QC6W%!$");
      boolean boolean0 = StringUtils.equalsIgnoreCase("java.lang.Object@17281a78", ", Length: ");
      String[] stringArray0 = StringUtils.split((String) null);
      String string4 = StringUtils.join(objectArray0, 'W');
      String[] stringArray1 = StringUtils.splitByWholeSeparator((String) null, (String) null);
      char[] charArray0 = new char[8];
      charArray0[0] = ' ';
      charArray0[1] = 'W';
      charArray0[2] = 'W';
      charArray0[3] = 'W';
      charArray0[4] = 'W';
      charArray0[5] = 'W';
      charArray0[6] = 'W';
      charArray0[7] = 'W';
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap(charArray0, 65, 9986);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test853()  throws Throwable  {
    try {
      String string0 = StringUtils.chomp("");
      String string1 = StringUtils.chomp("");
      String[] stringArray0 = new String[5];
      stringArray0[0] = "";
      stringArray0[1] = "";
      stringArray0[2] = "";
      stringArray0[3] = "";
      stringArray0[4] = "";
      String[] stringArray1 = StringUtils.stripAll(stringArray0, "");
      String string2 = StringUtils.join((Object[]) stringArray0, '4');
      boolean boolean0 = StringUtils.containsIgnoreCase("", "");
      Locale.Category locale_Category0 = Locale.Category.DISPLAY;
      Stack<Locale.Category> stack0 = new Stack<Locale.Category>();
      boolean boolean1 = stack0.add(locale_Category0);
      String string3 = StringUtils.join((Object[]) stringArray1, "IllegalAccessException occurred");
      String string4 = StringUtils.removeStartIgnoreCase("", "");
      boolean boolean2 = StringUtils.isBlank("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Minimum abbreviation width is 4
      StringUtils.abbreviate("4444", 3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test52_dup1()  throws Throwable  {
    try {
      int int0 = StringUtils.countMatches((CharSequence) null, (CharSequence) null);
      boolean boolean0 = StringUtils.equals((CharSequence) null, (CharSequence) null);
      Stack<Locale.Category> stack0 = new Stack<Locale.Category>();
      ListIterator<Locale.Category> listIterator0 = stack0.listIterator();
      String string0 = StringUtils.join((Iterator<?>) listIterator0, "9qR~Ha1D");
      int int1 = StringUtils.indexOfAny((CharSequence) "", "defects4j.instrumentation.enabled");
      boolean boolean1 = StringUtils.containsIgnoreCase("", "");
      Object[] objectArray0 = new Object[4];
      objectArray0[0] = (Object) null;
      objectArray0[1] = (Object) stack0;
      Locale.Category locale_Category0 = Locale.Category.DISPLAY;
      boolean boolean2 = stack0.add(locale_Category0);
      objectArray0[2] = (Object) "9qR~Ha1D";
      objectArray0[3] = (Object) "";
      String string1 = StringUtils.join(objectArray0, "");
      int int2 = StringUtils.indexOfDifference((CharSequence) "", (CharSequence) "");
      boolean boolean3 = StringUtils.isBlank("9qR~Ha1D");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Minimum abbreviation width is 4
      StringUtils.abbreviate("", 3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3100()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[3];
      Object object0 = new Object();
      objectArray0[1] = object0;
      Object object1 = new Object();
      objectArray0[2] = object1;
      Object object2 = new Object();
      Object object3 = new Object();
      Object object4 = new Object();
      Object object5 = new Object();
      Object object6 = new Object();
      String string0 = StringUtils.join(objectArray0, 'd');
      String string1 = StringUtils.rightPad("djava.lang.Object@6838f12bdjava.lang.Object@1e8e20c6", (-1515), "djava.lang.Object@6838f12bdjava.lang.Object@1e8e20c6");
      String[] stringArray0 = new String[6];
      stringArray0[0] = "djava.lang.Object@6838f12bdjava.lang.Object@1e8e20c6";
      stringArray0[1] = "djava.lang.Object@6838f12bdjava.lang.Object@1e8e20c6";
      stringArray0[2] = "djava.lang.Object@6838f12bdjava.lang.Object@1e8e20c6";
      stringArray0[3] = "djava.lang.Object@6838f12bdjava.lang.Object@1e8e20c6";
      stringArray0[4] = "djava.lang.Object@6838f12bdjava.lang.Object@1e8e20c6";
      stringArray0[5] = "djava.lang.Object@6838f12bdjava.lang.Object@1e8e20c6";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: djava.lang.Object@6838f12bdjava.lang.Object@1e8e20c6
      StringUtils.replaceEachRepeatedly("djava.lang.Object@6838f12bdjava.lang.Object@1e8e20c6", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2729()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[20];
      Object object0 = new Object();
      objectArray0[0] = object0;
      Object object1 = new Object();
      objectArray0[6] = object1;
      Object object2 = new Object();
      objectArray0[2] = object2;
      Object object3 = new Object();
      objectArray0[3] = object3;
      String string0 = StringUtils.join(objectArray0, 'h');
      String string1 = StringUtils.rightPad("java.lang.Object@2ebcd275hhjava.lang.Object@117a9ab0hjava.lang.Object@31be5fc2hhhjava.lang.Object@4846a0e0hhhhhhhhhhhhh", (-755), "97\"H;;}L_(/fs?iuD[");
      boolean boolean0 = StringUtils.containsAny((CharSequence) "java.lang.Object@2ebcd275hhjava.lang.Object@117a9ab0hjava.lang.Object@31be5fc2hhhjava.lang.Object@4846a0e0hhhhhhhhhhhhh", (CharSequence) "java.lang.Object@2ebcd275hhjava.lang.Object@117a9ab0hjava.lang.Object@31be5fc2hhhjava.lang.Object@4846a0e0hhhhhhhhhhhhh");
      Object[] objectArray1 = new Object[4];
      objectArray1[0] = object1;
      objectArray1[1] = object3;
      objectArray1[2] = (Object) "java.lang.Object@2ebcd275hhjava.lang.Object@117a9ab0hjava.lang.Object@31be5fc2hhhjava.lang.Object@4846a0e0hhhhhhhhhhhhh";
      objectArray1[3] = (Object) "97\"H;;}

public void test14()  throws Throwable  {
    try {
      CharBuffer[] charBufferArray0 = new CharBuffer[2];
      CharBuffer charBuffer0 = CharBuffer.allocate(656);
      CharBuffer charBuffer1 = charBuffer0.compact();
      charBufferArray0[0] = charBuffer0;
      CharBuffer charBuffer2 = CharBuffer.wrap((CharSequence) charBuffer0);
      charBufferArray0[1] = charBuffer2;
      CharBuffer charBuffer3 = CharBuffer.allocate(656);
      String string0 = StringUtils.join(charBufferArray0);
      String[] stringArray0 = StringUtils.splitPreserveAllTokens("", '@');
      char[] charArray0 = new char[2];
      charArray0[0] = '@';
      charArray0[1] = '@';
      Buffer buffer0 = charBuffer2.mark();
      CharBuffer charBuffer4 = CharBuffer.wrap(charArray0);
      String string1 = StringUtils.deleteWhitespace("");
      String[] stringArray1 = StringUtils.splitByCharacterType("");
      String string2 = ".h\"\"q!BN|3'r";
      // Undeclared exception: java.nio.BufferUnderflowException
      // no message in exception (getMessage() returned null)
      charBuffer0.get(charArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1695()  throws Throwable  {
    try {
      String string0 = StringUtils.substringAfterLast(", Length: 0", " is not in the range '0' - '9'");
      int int0 = StringUtils.ordinalIndexOf("", ", Length: 0", 4324);
      boolean boolean0 = StringUtils.isAllLowerCase(" is not in the range '0' - '9'");
      String string1 = StringUtils.chop("zfF");
      String string2 = StringUtils.chomp(" is not in the range '0' - '9'");
      String[] stringArray0 = StringUtils.split("zf", " is not in the range '0' - '9'", 4324);
      String string3 = StringUtils.join((Object[]) stringArray0);
      String string4 = StringUtils.upperCase("");
      boolean boolean1 = StringUtils.isNotEmpty(" is not in the range '0' - '9'");
      String string5 = StringUtils.reverseDelimited("zf", '`');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Threshold must not be negative
      StringUtils.getLevenshteinDistance((CharSequence) "zf", (CharSequence) "zf", (-2326));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test469()  throws Throwable  {
    try {
      String[] stringArray0 = StringUtils.splitPreserveAllTokens("The character ", 'G');
      String string0 = StringUtils.join((Locale.Category[]) null);
      String string1 = StringUtils.removeEndIgnoreCase("P/9K(#+DjRDDQ*vIy~-", "The character ");
      String string2 = StringUtils.join((Object[]) null, 'G', 3828, 3828);
      int int0 = StringUtils.indexOfDifference((CharSequence) null, (CharSequence) null);
      String string3 = StringUtils.removeStartIgnoreCase("-1G7NblIJp*XpLi", (String) null);
      StringUtils stringUtils0 = new StringUtils();
      String string4 = StringUtils.abbreviateMiddle("-1G7NblIJp*XpLi", "The character ", 3853);
      int int1 = StringUtils.indexOfIgnoreCase((CharSequence) null, (CharSequence) "The character ", (-609));
      boolean boolean0 = StringUtils.contains((CharSequence) "-1G7NblIJp*XpLi", (CharSequence) "The character ");
      String string5 = StringUtils.defaultString(" is less than 0: ");
      String string6 = StringUtils.center((String) null, (-1), '%');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Minimum abbreviation width is 4
      StringUtils.abbreviate(" is less than 0: ", (-253));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test100()  throws Throwable  {
    try {
      String string0 = StringUtils.reverse("|t;m#K=Qk");
      int int0 = StringUtils.lastIndexOfAny("|t;m#K=Qk", (CharSequence[]) null);
      String[] stringArray0 = StringUtils.splitPreserveAllTokens("kQ=K#m;t|", 'j');
      String string1 = StringUtils.join((Locale.Category[]) null);
      String string2 = StringUtils.removeEndIgnoreCase((String) null, " is less than 0: ");
      String string3 = StringUtils.join((Object[]) stringArray0, 'j', (-1), (-1));
      int int1 = StringUtils.indexOfDifference((CharSequence) null, (CharSequence) "");
      String string4 = StringUtils.removeStartIgnoreCase("-1G7NblIJp*XpLi", "");
      StringUtils stringUtils0 = new StringUtils();
      String string5 = StringUtils.abbreviateMiddle("", "|t;m#K=Qk", 373);
      int int2 = StringUtils.indexOfIgnoreCase((CharSequence) "", (CharSequence) "-1G7NblIJp*XpLi", 0);
      boolean boolean0 = StringUtils.contains((CharSequence) "-1G7NblIJp*XpLi", (CharSequence) "-1G7NblIJp*XpLi");
      String string6 = StringUtils.defaultString("decompose");
      String string7 = StringUtils.center("T 3", 0, 'j');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Minimum abbreviation width is 4
      StringUtils.abbreviate("p{InCombiningDiacriticalMarks}+", 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test42()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[3];
      Object object0 = new Object();
      objectArray0[0] = object0;
      Object object1 = new Object();
      objectArray0[1] = object1;
      Object object2 = new Object();
      objectArray0[2] = object2;
      String string0 = null;
      String string1 = StringUtils.join(objectArray0, (String) null);
      char[] charArray0 = new char[4];
      charArray0[0] = 'E';
      charArray0[1] = 'o';
      charArray0[2] = 'e';
      charArray0[3] = 'X';
      CharBuffer charBuffer0 = CharBuffer.wrap(charArray0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap(charArray0, 127, 127);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test28()  throws Throwable  {
    try {
      String[] stringArray0 = StringUtils.splitPreserveAllTokens("t0rtuUDxC", ';');
      Object[] objectArray0 = new Object[8];
      objectArray0[0] = (Object) "t0rtuUDxC";
      objectArray0[1] = (Object) "t0rtuUDxC";
      objectArray0[2] = (Object) "t0rtuUDxC";
      Object object0 = new Object();
      objectArray0[3] = object0;
      objectArray0[4] = (Object) "t0rtuUDxC";
      Object object1 = new Object();
      objectArray0[5] = object1;
      Object object2 = new Object();
      objectArray0[6] = object2;
      objectArray0[7] = (Object) "t0rtuUDxC";
      String string0 = StringUtils.join(objectArray0, 'p');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // TimeToLive of -1 is less than 0: t0rtuUDxCpt0rtuUDxCpt0rtuUDxCpjava.lang.Object@35f94528pt0rtuUDxCpjava.lang.Object@1f764e75pjava.lang.Object@608e3dffpt0rtuUDxC
      StringUtils.replaceEachRepeatedly("t0rtuUDxCpt0rtuUDxCpt0rtuUDxCpjava.lang.Object@35f94528pt0rtuUDxCpjava.lang.Object@1f764e75pjava.lang.Object@608e3dffpt0rtuUDxC", stringArray0, stringArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1336()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[0];
      String string0 = StringUtils.join(objectArray0);
      String string1 = StringUtils.remove((String) null, "");
      String[] stringArray0 = new String[8];
      stringArray0[0] = null;
      String string2 = "Array element ";
      String[] stringArray1 = StringUtils.splitByWholeSeparatorPreserveAllTokens("}8O#^:4C", "2T|6[7z'Fi*e");
      int int0 = StringUtils.indexOfIgnoreCase((CharSequence) "", (CharSequence) "");
      String string3 = "$^aKt$";
      String[] stringArray2 = StringUtils.splitByWholeSeparator("hzbX(", "$^aKt$", 0);
      String string4 = StringUtils.leftPad("hzbX(", 2174);
      String[] stringArray3 = StringUtils.splitByCharacterTypeCamelCase("Ms#/p]>a&$5M>N%W`[");
      String string5 = StringUtils.join((Object[]) stringArray3, "`mC>");
      Locale locale0 = new Locale("cCmtP57&L?sMJ0T5ws");
      Set<Character> set0 = locale0.getExtensionKeys();
      Locale locale1 = Locale.FRANCE;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      locale1.getDisplayLanguage((Locale) null);
    }

public void test96()  throws Throwable  {
    try {
      char[] charArray0 = new char[3];
      charArray0[0] = 'o';
      charArray0[1] = 'M';
      charArray0[2] = 'H';
      CharBuffer charBuffer0 = CharBuffer.wrap(charArray0);
      boolean boolean0 = StringUtils.isNumeric(charBuffer0);
      CharBuffer[] charBufferArray0 = new CharBuffer[5];
      charBufferArray0[0] = charBuffer0;
      charBufferArray0[1] = charBuffer0;
      charBufferArray0[2] = charBuffer0;
      char[] charArray1 = new char[6];
      charArray1[0] = 'o';
      charArray1[1] = 'M';
      charArray1[2] = 'o';
      charArray1[3] = 'M';
      charArray1[4] = 'H';
      charArray1[5] = 'H';
      CharBuffer charBuffer1 = CharBuffer.wrap(charArray1);
      charBufferArray0[3] = charBuffer1;
      CharBuffer charBuffer2 = charBuffer1.get(charArray0);
      charBufferArray0[4] = charBuffer0;
      String string0 = StringUtils.join(charBufferArray0);
      String string1 = StringUtils.removeEndIgnoreCase("oMooMooMoMHHoMo", "oMooMooMoMHHoMo");
      CharBuffer charBuffer3 = charBuffer1.duplicate();
      String string2 = "The character ";
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      charBuffer1.get((-840));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test42_dup1()  throws Throwable  {
    try {
      String string0 = StringUtils.stripAccents("");
      String[] stringArray0 = StringUtils.splitPreserveAllTokens("", "");
      String string1 = StringUtils.substringBetween("", "", "");
      boolean boolean0 = StringUtils.isBlank("");
      String string2 = "Threshold must not be negative";
      String[] stringArray1 = StringUtils.splitByWholeSeparatorPreserveAllTokens("Threshold must not be negative", "Array element ");
      int int0 = StringUtils.indexOfIgnoreCase((CharSequence) "Array element ", (CharSequence) "Threshold must not be negative");
      String[] stringArray2 = StringUtils.splitByWholeSeparator("Threshold must not be negative", "cCmtP507&L?sMJ0T5ws", (-1));
      String string3 = StringUtils.removeEnd("", "");
      String string4 = StringUtils.leftPad("`mC>", (-1));
      String string5 = "ej$Glt,2+dn?";
      String string6 = StringUtils.rightPad("ej$Glt,2+dn?", (-1), "hdItJ^B#f6%{N-1(_iq");
      String[] stringArray3 = StringUtils.splitByCharacterTypeCamelCase("hdItJ^B#f6%{N-1(_iq");
      String string7 = StringUtils.join((Object[]) stringArray2, "");
      String string8 = "[W71?<?e%}HEI@";
      Locale locale0 = new Locale("Array element ");
      Set<Character> set0 = locale0.getExtensionKeys();
      Locale locale1 = null;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      locale0.getDisplayLanguage((Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test38()  throws Throwable  {
    try {
      String string0 = StringUtils.trim("defects4j.instrumentation.enabled");
      String string1 = StringUtils.replaceChars("", "", "");
      String string2 = StringUtils.defaultString("defects4j.instrumentation.enabled", "");
      int int0 = StringUtils.indexOfIgnoreCase((CharSequence) "", (CharSequence) "", 4);
      String string3 = StringUtils.uncapitalize("defects4j.instrumentation.enabled");
      int int1 = StringUtils.lastIndexOfIgnoreCase((CharSequence) "defects4j.instrumentation.enabled", (CharSequence) "defects4j.instrumentation.enabled", (-1));
      boolean boolean0 = StringUtils.contains((CharSequence) "", (CharSequence) "defects4j.instrumentation.enabled");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) "defects4j.instrumentation.enabled";
      objectArray0[1] = (Object) "";
      objectArray0[2] = (Object) "";
      objectArray0[3] = (Object) "defects4j.instrumentation.enabled";
      objectArray0[4] = (Object) "defects4j.instrumentation.enabled";
      objectArray0[5] = (Object) "defects4j.instrumentation.enabled";
      objectArray0[6] = (Object) "defects4j.instrumentation.enabled";
      String string4 = StringUtils.join(objectArray0, '^');
      String string5 = StringUtils.stripStart("7JMNQ5&-Ka:r9}", "Arguments cannot both be null");
      String string6 = StringUtils.substringBetween("", "7JMNQ5&-Ka:r9}");
      String string7 = StringUtils.replaceChars("", 't', 't');
      int int2 = StringUtils.indexOf((CharSequence) "defects4j.instrumentation.enabled", (CharSequence) "7JMNQ5&-Ka:r9}

public void test38_dup1()  throws Throwable  {
    try {
      String string0 = StringUtils.trim("defects4j.instrumentation.enabled");
      String string1 = StringUtils.replaceChars("", "", "");
      String string2 = StringUtils.defaultString("defects4j.instrumentation.enabled", "");
      int int0 = StringUtils.indexOfIgnoreCase((CharSequence) "", (CharSequence) "", 4);
      String string3 = StringUtils.uncapitalize("defects4j.instrumentation.enabled");
      int int1 = StringUtils.lastIndexOfIgnoreCase((CharSequence) "defects4j.instrumentation.enabled", (CharSequence) "defects4j.instrumentation.enabled", (-1));
      boolean boolean0 = StringUtils.contains((CharSequence) "", (CharSequence) "defects4j.instrumentation.enabled");
      Object[] objectArray0 = new Object[7];
      objectArray0[0] = (Object) "defects4j.instrumentation.enabled";
      objectArray0[1] = (Object) "";
      objectArray0[2] = (Object) "";
      objectArray0[3] = (Object) "defects4j.instrumentation.enabled";
      objectArray0[4] = (Object) "defects4j.instrumentation.enabled";
      objectArray0[5] = (Object) "defects4j.instrumentation.enabled";
      objectArray0[6] = (Object) "defects4j.instrumentation.enabled";
      String string4 = StringUtils.join(objectArray0, '^');
      String string5 = StringUtils.stripStart("7JMNQ5&-Ka:r9}", "Arguments cannot both be null");
      String string6 = StringUtils.substringBetween("", "7JMNQ5&-Ka:r9}

public void test2()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[0];
      String string0 = StringUtils.join(objectArray0);
      String string1 = StringUtils.remove((String) null, "");
      String string2 = StringUtils.overlay((String) null, (String) null, 65, 65);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      StringUtils.lowerCase("", (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1093()  throws Throwable  {
    try {
      String string0 = "org.apache.commons.lang3.CharUtils";
      String string1 = "decompose";
      String string2 = StringUtils.remove("Search and Replace array lengths don't match: Search and Replace array lengths don't match: ", '/');
      CharSequence[] charSequenceArray0 = new CharSequence[1];
      Object[] objectArray0 = new Object[5];
      objectArray0[2] = (Object) "Search and Replace array lengths don't match: Search and Replace array lengths don't match: ";
      Object object0 = new Object();
      objectArray0[2] = object0;
      objectArray0[3] = (Object) "_";
      objectArray0[4] = (Object) "Search and Replace array lengths don't match: Search and Replace array lengths don't match: ";
      String string3 = StringUtils.join(objectArray0);
      charSequenceArray0[0] = (CharSequence) "java.lang.Object@2dc6b250_Search and Replace array lengths don't match: Search and Replace array lengths don't match: ";
      boolean boolean0 = StringUtils.startsWithAny("decompose", charSequenceArray0);
      boolean boolean1 = StringUtils.containsWhitespace("Search and Replace array lengths don't match: Search and Replace array lengths don't match: ");
      boolean boolean2 = StringUtils.isAllUpperCase(charSequenceArray0[0]);
      int int0 = 1081;
      String string4 = StringUtils.mid("_", (-1020), 1081);
      String string5 = StringUtils.remove("_", 'C');
      // Undeclared exception: java.lang.IllegalArgumentException
      // no message in exception (getMessage() returned null)
      CharBuffer.allocate((-2700));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1068()  throws Throwable  {
    try {
      String string0 = " is not";
      String string1 = StringUtils.normalizeSpace(" is not");
      int int0 = StringUtils.indexOf((CharSequence) "is not", (-2295), (-2295));
      Object[] objectArray0 = new Object[1];
      objectArray0[0] = (Object) " is not";
      String string2 = StringUtils.join(objectArray0, '9', (-1), (-1));
      char[] charArray0 = new char[9];
      charArray0[0] = '9';
      charArray0[1] = '9';
      charArray0[2] = '9';
      charArray0[3] = '9';
      charArray0[4] = 'w';
      charArray0[5] = '9';
      charArray0[6] = '9';
      charArray0[7] = '#';
      charArray0[8] = '9';
      boolean boolean0 = StringUtils.containsOnly((CharSequence) "", charArray0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap((CharSequence) "", 25, 25);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1100()  throws Throwable  {
    try {
      String string0 = StringUtils.normalizeSpace(" is not");
      int int0 = StringUtils.indexOf((CharSequence) "is not", (-2295), (-2295));
      Object[] objectArray0 = new Object[1];
      String string1 = StringUtils.join(objectArray0, '9', (-1), (-1));
      char[] charArray0 = new char[9];
      charArray0[1] = '9';
      charArray0[2] = '9';
      charArray0[3] = '9';
      charArray0[4] = 'w';
      charArray0[6] = '9';
      charArray0[7] = '#';
      charArray0[8] = '9';
      boolean boolean0 = StringUtils.containsOnly((CharSequence) "", charArray0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap((CharSequence) "", 25, 25);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1366()  throws Throwable  {
    try {
      char[] charArray0 = new char[3];
      Object[] objectArray0 = new Object[0];
      String string0 = StringUtils.join_original(objectArray0);
      boolean boolean0 = StringUtils.containsOnly((CharSequence) "", charArray0);
      int int0 = StringUtils.indexOf((CharSequence) "", (CharSequence) "", (-649));
      String string1 = "org.apache.commons.lang3.exception.CloneFailedException";
      String string2 = StringUtils.center("[YMN", (-649), "");
      Vector<Object> vector0 = new Vector<Object>();
      String string3 = StringUtils.join((Iterable<?>) vector0, "FD");
      CharBuffer charBuffer0 = CharBuffer.allocate(0);
      boolean boolean1 = vector0.add((Object) charBuffer0);
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.EXTENDED_FILTERING;
      Locale.FilteringMode[] locale_FilteringModeArray0 = Locale.FilteringMode.values();
      boolean boolean2 = vector0.add((Object) "");
      vector0.addElement((Object) null);
      String[] stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("FD", "");
      boolean boolean3 = StringUtils.isAsciiPrintable("");
      Stream<Object> stream0 = vector0.parallelStream();
      boolean boolean4 = StringUtils.containsWhitespace("");
      // Undeclared exception: java.lang.ArrayStoreException
      // no message in exception (getMessage() returned null)
      vector0.toArray(locale_FilteringModeArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test790()  throws Throwable  {
    try {
      int int0 = 70;
      String string0 = StringUtils.substring("~k|`-nLoJ|JMI", 70, 3);
      boolean boolean0 = StringUtils.containsWhitespace("");
      int int1 = StringUtils.length("");
      boolean boolean1 = StringUtils.endsWithIgnoreCase("", "~k|`-nLoJ|JMI");
      String string1 = StringUtils.substringAfterLast("~k|`-nLoJ|JMI", "");
      Object[] objectArray0 = new Object[6];
      objectArray0[0] = (Object) "";
      objectArray0[1] = (Object) "~k|`-nLoJ|JMI";
      objectArray0[2] = (Object) "~k|`-nLoJ|JMI";
      objectArray0[3] = (Object) "";
      objectArray0[4] = (Object) "";
      objectArray0[5] = (Object) "";
      String string2 = StringUtils.join(objectArray0, "", 0, 3);
      String string3 = "d";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Minimum abbreviation width is 4
      StringUtils.abbreviate("d", 3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test237()  throws Throwable  {
    try {
      CharSequence[] charSequenceArray0 = new CharSequence[6];
      String string0 = "V";
      String string1 = StringUtils.join((Object[]) charSequenceArray0, "V");
      int int0 = StringUtils.lastIndexOf((CharSequence) "V", (CharSequence) "V", 226);
      String string2 = "The character must not be null5'y;D5";
      String[] stringArray0 = StringUtils.splitByWholeSeparator("V", "The character must not be null5'y;D5");
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap((CharSequence) ", '", 0, 32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test924()  throws Throwable  {
    try {
      String string0 = StringUtils.repeat('v', 64);
      boolean boolean0 = StringUtils.isNumeric("vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv");
      String[] stringArray0 = new String[0];
      String string1 = StringUtils.repeat('v', 64);
      String[] stringArray1 = new String[0];
      String string2 = StringUtils.replaceEachRepeatedly("vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv", stringArray0, stringArray1);
      String string3 = StringUtils.abbreviate("vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv", 256, 64);
      String string4 = StringUtils.reverseDelimited("vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv", 'V');
      boolean boolean1 = StringUtils.isBlank("vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv");
      String string5 = StringUtils.abbreviateMiddle("The character ", "q}!otfyy|]_XZOFko", 64);
      String string6 = StringUtils.capitalize("r>T[~7f\"P[cow");
      int int0 = StringUtils.indexOfDifference((CharSequence[]) stringArray0);
      int int1 = StringUtils.lastIndexOf((CharSequence) "vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv", 256, 256);
      String string7 = StringUtils.join((Object[]) stringArray0, "The character ", (-1), (-1));
      int int2 = StringUtils.indexOf((CharSequence) "q}

public void test8()  throws Throwable  {
    try {
      String string0 = StringUtils.removeStartIgnoreCase("!WA", "!WA");
      boolean boolean0 = StringUtils.isAllUpperCase("");
      int int0 = 1600;
      int int1 = StringUtils.lastOrdinalIndexOf("", "!WA", 1600);
      String string1 = StringUtils.substring("!WA", (-1635), 1600);
      Object[] objectArray0 = new Object[2];
      objectArray0[0] = (Object) "!WA";
      objectArray0[1] = (Object) "";
      char char0 = '_';
      String string2 = StringUtils.join(objectArray0, '_');
      String[] stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("", "Search and Replace array lengths don't match: ");
      String string3 = StringUtils.difference("!WA", "");
      String string4 = StringUtils.replace("", "E* -E.j79=Yo3z", "Cannot store ", 1600);
      String[] stringArray1 = StringUtils.splitByWholeSeparatorPreserveAllTokens("", "Cannot store ");
      String string5 = StringUtils.replace("", "E* -E.j79=Yo3z", "", (-1635));
      int int2 = (-1849);
      Vector<Object> vector0 = null;
      vector0 = new Vector<Object>((-1849));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test76_dup1()  throws Throwable  {
    try {
      Vector<CharBuffer> vector0 = new Vector<CharBuffer>(0, 0);
      boolean boolean0 = vector0.add((CharBuffer) null);
      Object object0 = vector0.clone();
      vector0.trimToSize();
      String string0 = StringUtils.join((Iterable<?>) vector0, "");
      Object[] objectArray0 = new Object[0];
      String string1 = StringUtils.join_original(objectArray0);
      String string2 = "";
      String string3 = StringUtils.leftPad("", 0, '`');
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      StringUtils.upperCase("", (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[0];
      String string0 = StringUtils.join(objectArray0, '-');
      String string1 = "";
      String string2 = StringUtils.stripEnd("", "");
      String string3 = StringUtils.strip("");
      Stack<CharBuffer> stack0 = new Stack<CharBuffer>();
      Iterator<CharBuffer> iterator0 = stack0.iterator();
      String string4 = StringUtils.join(iterator0, '-');
      String string5 = StringUtils.substringBetween("", "Arguments cannot both be null");
      int int0 = StringUtils.lastIndexOfIgnoreCase((CharSequence) "Arguments cannot both be null", (CharSequence) "", 2);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap((CharSequence) "", 2, 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1838()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[2];
      Object object0 = new Object();
      objectArray0[1] = object0;
      String string0 = StringUtils.join(objectArray0);
      boolean boolean0 = StringUtils.isAlphaSpace("java.lang.Object@84cad2a");
      String string1 = StringUtils.join(objectArray0, 'S');
      String string2 = "\\u0";
      String string3 = StringUtils.substring(string2, (-1995));
      int int0 = StringUtils.getLevenshteinDistance((CharSequence) "Sjava.lang.Object@84cad2a", (CharSequence) string3, 9998);
      String[] stringArray0 = new String[3];
      stringArray0[0] = string3;
      stringArray0[1] = "Sjava.lang.Object@84cad2a";
      stringArray0[2] = "java.lang.Object@84cad2a";
      String string4 = StringUtils.replaceEach(string2, stringArray0, (String[]) null);
      String string5 = StringUtils.repeat("(e4hM7\f&A}Y", (String) null, (-1995));
      String string6 = StringUtils.rightPad("cmI5qi64M@S>\"", (-3522));
      int int1 = StringUtils.lastOrdinalIndexOf("ox3kTckz}

public void test14_dup2()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      Object[] objectArray0 = new Object[4];
      objectArray0[0] = (Object) stringWriter0;
      objectArray0[1] = (Object) stringWriter0;
      objectArray0[2] = (Object) stringWriter0;
      objectArray0[3] = (Object) stringWriter0;
      String string0 = StringUtils.join(objectArray0, 'j');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -776
      stringWriter0.append((CharSequence) "jjj", 65, (-711));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2478()  throws Throwable  {
    try {
      String[] stringArray0 = new String[1];
      String[] stringArray1 = StringUtils.stripAll(stringArray0, stringArray0[0]);
      int int0 = StringUtils.indexOfDifference((CharSequence[]) stringArray1);
      String string0 = StringUtils.join((Object[]) stringArray0);
      String[] stringArray2 = StringUtils.split("5> 0u^9SgSTC", 'U');
      String string1 = "";
      String string2 = StringUtils.join((Object[]) stringArray1, 'U');
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.EXTENDED_FILTERING;
      Object object0 = new Object();
      Object object1 = new Object();
      Locale.FilteringMode[] locale_FilteringModeArray0 = new Locale.FilteringMode[2];
      locale_FilteringModeArray0[1] = locale_FilteringMode0;
      String string3 = StringUtils.join(locale_FilteringModeArray0);
      char[] charArray0 = new char[9];
      charArray0[0] = '|';
      charArray0[1] = '|';
      charArray0[2] = 'U';
      charArray0[4] = 'U';
      charArray0[5] = '|';
      charArray0[6] = '|';
      charArray0[7] = '|';
      charArray0[8] = '|';
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap(charArray0, 459, (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2285()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[0];
      String string0 = StringUtils.join(objectArray0);
      String string1 = StringUtils.center("", 0, '=');
      String string2 = StringUtils.replaceChars("-*|^BGE\tq", '0', '0');
      String string3 = "?yf9Sh4xPj7";
      String string4 = StringUtils.chop("?yf9Sh4xPj7");
      boolean boolean0 = StringUtils.isAlphanumericSpace("?yf9Sh4xPj");
      boolean boolean1 = StringUtils.contains((CharSequence) "-*|^BGE\tq", 0);
      String string5 = StringUtils.rightPad("", 0);
      Object object0 = new Object();
      Object object1 = new Object();
      Object object2 = new Object();
      String string6 = StringUtils.join(objectArray0, 'g');
      char[] charArray0 = new char[4];
      charArray0[0] = '0';
      boolean boolean2 = StringUtils.containsNone((CharSequence) "", charArray0);
      String[] stringArray0 = StringUtils.splitPreserveAllTokens("", "J(p~BEDiJO3Fq]");
      String string7 = StringUtils.reverseDelimited("N", 'x');
      LinkedList<Object> linkedList0 = new LinkedList<Object>();
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 800, Size: 0
      linkedList0.listIterator(800);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2181()  throws Throwable  {
    try {
      String string0 = StringUtils.rightPad("", 0);
      String string1 = StringUtils.join((Object[]) null, "");
      String string2 = StringUtils.reverseDelimited("~hp%UkWtZN8v>V@q", 'I');
      CharSequence[] charSequenceArray0 = new CharSequence[7];
      CharSequence charSequence0 = StringUtils.defaultIfEmpty((CharSequence) "", (CharSequence) "~hp%UkWtZN8v>V@q");
      charSequenceArray0[0] = (CharSequence) "~hp%UkWtZN8v>V@q";
      String string3 = StringUtils.stripToNull("The Array must not be null");
      Object object0 = new Object();
      Object object1 = new Object();
      Object object2 = new Object();
      String string4 = StringUtils.join((Object[]) charSequenceArray0, (String) null);
      String string5 = StringUtils.join((Object[]) null);
      boolean boolean0 = StringUtils.isBlank("The Array must not be null");
      boolean boolean1 = StringUtils.containsWhitespace((CharSequence) null);
      String string6 = StringUtils.join_original((Object[]) null);
      Vector<Locale.FilteringMode> vector0 = new Vector<Locale.FilteringMode>();
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // 0 >= 0
      vector0.removeElementAt(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2150()  throws Throwable  {
    try {
      String string0 = "DNF;dHj*dF";
      String string1 = StringUtils.replaceChars((String) null, 'M', '0');
      boolean boolean0 = StringUtils.isAlphanumericSpace((CharSequence) null);
      String string2 = StringUtils.rightPad("k`y^?u)4A$CB2", 0);
      Object object0 = new Object();
      Object[] objectArray0 = new Object[9];
      objectArray0[0] = (Object) null;
      objectArray0[1] = (Object) null;
      Object object1 = new Object();
      objectArray0[3] = object1;
      objectArray0[4] = objectArray0[0];
      objectArray0[5] = (Object) "k`y^?u)4A$CB2";
      objectArray0[6] = (Object) null;
      objectArray0[7] = (Object) "DNF;dHj*dF";
      objectArray0[8] = (Object) null;
      String string3 = StringUtils.join(objectArray0, '0');
      char[] charArray0 = new char[3];
      charArray0[0] = '0';
      charArray0[1] = '0';
      charArray0[2] = '0';
      boolean boolean1 = StringUtils.containsNone((CharSequence) null, charArray0);
      String[] stringArray0 = StringUtils.splitPreserveAllTokens(")", "000java.lang.Object@4d2a38a600k`y^?u)4A$CB200DNF;dHj*dF0");
      String string4 = StringUtils.reverseDelimited("DNF;dHj*dF", '0');
      LinkedList<Object> linkedList0 = new LinkedList<Object>();
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 3116, Size: 0
      linkedList0.listIterator(3116);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test56()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[0];
      String string0 = StringUtils.join(objectArray0);
      String string1 = "";
      String string2 = StringUtils.center("", 0, '=');
      CharBuffer charBuffer0 = CharBuffer.wrap((CharSequence) "");
      CharBuffer charBuffer1 = CharBuffer.wrap((CharSequence) "");
      int int0 = charBuffer0.read(charBuffer1);
      CharBuffer charBuffer2 = charBuffer0.slice();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      charBuffer0.put((String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3233()  throws Throwable  {
    try {
      String string0 = "";
      char char0 = 'o';
      Object[] objectArray0 = new Object[3];
      objectArray0[0] = (Object) "";
      objectArray0[1] = (Object) "";
      objectArray0[2] = (Object) "";
      String string1 = StringUtils.join(objectArray0, 'o', (-1), (-1556));
      Locale.Category locale_Category0 = Locale.Category.FORMAT;
      Locale.Category locale_Category1 = Locale.Category.FORMAT;
      Locale.Category locale_Category2 = Locale.Category.FORMAT;
      Locale.Category[] locale_CategoryArray0 = new Locale.Category[5];
      locale_CategoryArray0[0] = locale_Category2;
      locale_CategoryArray0[1] = locale_Category1;
      locale_CategoryArray0[2] = locale_Category0;
      locale_CategoryArray0[3] = locale_Category0;
      locale_CategoryArray0[4] = locale_Category2;
      String string2 = StringUtils.join(locale_CategoryArray0);
      int int0 = (-2202);
      String string3 = StringUtils.abbreviateMiddle("FORMATFORMATFORMATFORMATFORMAT", "sun.text.Normalizer", (-2202));
      LinkedHashSet<Locale.Category> linkedHashSet0 = new LinkedHashSet<Locale.Category>();
      ArrayList<Object> arrayList0 = null;
      arrayList0 = new ArrayList<Object>((-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1437()  throws Throwable  {
    try {
      String string0 = StringUtils.stripToNull("");
      Object[] objectArray0 = new Object[9];
      objectArray0[0] = (Object) "";
      objectArray0[1] = (Object) "";
      objectArray0[2] = (Object) null;
      objectArray0[3] = (Object) "";
      objectArray0[4] = (Object) "";
      objectArray0[5] = (Object) "";
      String string1 = StringUtils.join(objectArray0, "");
      String[] stringArray0 = StringUtils.substringsBetween("O]D~dV/", "O]D~dV/", "S1/.V88;L8, 'S1/.V88;L8, 'S1/.V88;L8, 'S1/.V88;L8, 'S1/.V88;L8, 'S1/.V88;L8, 'S1/.V88;L8, 'S1/.V88;L8, 'S1/.V88;L8, 'S1/.V88;L8, 'S1/.V88;L8, 'S1/.V88;L8, ', '");
      String string2 = StringUtils.reverseDelimited("", '4');
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap((CharSequence) "O]D~dV/", 256, 997);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1127()  throws Throwable  {
    try {
      String string0 = StringUtils.capitalize("!uu-cd1[o\"8Ifp/m");
      Locale.FilteringMode[] locale_FilteringModeArray0 = new Locale.FilteringMode[1];
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.MAP_EXTENDED_RANGES;
      locale_FilteringModeArray0[0] = locale_FilteringMode0;
      String string1 = StringUtils.join(locale_FilteringModeArray0);
      String string2 = StringUtils.capitalize("MAP_EXTENDED_RANGES");
      String string3 = StringUtils.remove("MAP_EXTENDED_RANGES", "!uu-cd1[o\"8Ifp/m");
      boolean boolean0 = StringUtils.containsOnly((CharSequence) "MAP_EXTENDED_RANGES", "!uu-cd1[o\"8Ifp/m");
      String string4 = "D6j'[=:2K<\":gRU_4";
      String[] stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("b", "D6j'[=:2K<\":gRU_4", 0);
      String string5 = StringUtils.capitalize("W%");
      String string6 = StringUtils.join_original((Object[]) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Minimum abbreviation width is 4
      StringUtils.abbreviate("W%", 97, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1022()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[7];
      Object object0 = new Object();
      objectArray0[0] = object0;
      Object object1 = new Object();
      objectArray0[1] = object1;
      Object object2 = new Object();
      objectArray0[2] = object2;
      Object object3 = new Object();
      objectArray0[1] = object3;
      Object object4 = new Object();
      objectArray0[4] = object4;
      Object object5 = new Object();
      objectArray0[5] = object5;
      Object object6 = new Object();
      objectArray0[6] = object6;
      String string0 = StringUtils.join(objectArray0, "Mw:%&^^?4");
      String string1 = StringUtils.join(objectArray0);
      StringUtils stringUtils0 = new StringUtils();
      int int0 = StringUtils.lastIndexOf((CharSequence) "java.lang.Object@3d814733java.lang.Object@5382bc99java.lang.Object@33315425java.lang.Object@530b003ejava.lang.Object@64847db3java.lang.Object@22a473ce", (-1));
      Stack<CharBuffer> stack0 = new Stack<CharBuffer>();
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: -1
      stack0.listIterator((-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1634()  throws Throwable  {
    try {
      String string0 = StringUtils.substringAfterLast("sun.text.Normalizer", "'m^-IfN*");
      int int0 = StringUtils.lastIndexOf((CharSequence) "", (-6));
      String[] stringArray0 = StringUtils.splitByCharacterType("");
      String string1 = StringUtils.left((String) null, (-1));
      String string2 = StringUtils.chomp("PoDJ[y+CB1f*czRIru");
      boolean boolean0 = StringUtils.startsWithIgnoreCase("sun.text.Normalizer", "PoDJ[y+CB1f*czRIru");
      boolean boolean1 = StringUtils.isEmpty("'m^-IfN*");
      String string3 = StringUtils.join((Object[]) stringArray0);
      String string4 = StringUtils.right("", (-189));
      Object object0 = new Object();
      Object object1 = new Object();
      String string5 = StringUtils.defaultString("PoDJ[y+CB1f*czRIru");
      int int1 = StringUtils.lastIndexOf((CharSequence) "", (CharSequence) "'m^-IfN*", 128);
      String string6 = StringUtils.reverseDelimited("sun.text.Normalizer", 'x');
      boolean boolean2 = StringUtils.equalsIgnoreCase("", "t.Normalizerxsun.te");
      CharBuffer[] charBufferArray0 = new CharBuffer[9];
      char[] charArray0 = new char[0];
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap(charArray0, (-1), 7);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1344()  throws Throwable  {
    try {
      String string0 = StringUtils.substringAfterLast("sun.text.Normalizer", "'m^-IfN*");
      int int0 = StringUtils.lastIndexOf((CharSequence) "", (-6));
      String[] stringArray0 = StringUtils.splitByCharacterType("");
      String string1 = StringUtils.left((String) null, (-1));
      String string2 = "PoDJ[y+CB1f*czRIru";
      String string3 = StringUtils.chomp("PoDJ[y+CB1f*czRIru");
      boolean boolean0 = StringUtils.startsWithIgnoreCase("sun.text.Normalizer", "PoDJ[y+CB1f*czRIru");
      boolean boolean1 = StringUtils.isAlpha("PoDJ[y+CB1f*czRIru");
      boolean boolean2 = StringUtils.isEmpty("'m^-IfN*");
      String string4 = StringUtils.join((Object[]) stringArray0);
      String string5 = StringUtils.right("", (-189));
      Object object0 = new Object();
      Object object1 = new Object();
      String string6 = StringUtils.defaultString("PoDJ[y+CB1f*czRIru");
      int int1 = 128;
      int int2 = StringUtils.lastIndexOf((CharSequence) "", (CharSequence) "'m^-IfN*", 128);
      String string7 = StringUtils.reverseDelimited("sun.text.Normalizer", 'x');
      boolean boolean3 = StringUtils.equalsIgnoreCase("", "t.Normalizerxsun.te");
      CharBuffer[] charBufferArray0 = new CharBuffer[9];
      char[] charArray0 = new char[0];
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap(charArray0, (-1), 7);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1166()  throws Throwable  {
    try {
      CharSequence[] charSequenceArray0 = new CharSequence[6];
      String string0 = StringUtils.rightPad("^X.tU)Y-;IPv~y'M", 0, '!');
      String string1 = StringUtils.strip("^X.tU)Y-;IPv~y'M");
      charSequenceArray0[1] = (CharSequence) "^X.tU)Y-;IPv~y'M";
      Class<Object> class0 = Object.class;
      ServiceLoader<Object> serviceLoader0 = ServiceLoader.load(class0);
      Iterator<Object> iterator0 = serviceLoader0.iterator();
      String string2 = StringUtils.join(iterator0, "^X.tU)Y-;IPv~y'M");
      charSequenceArray0[2] = (CharSequence) "";
      String string3 = StringUtils.stripToEmpty("");
      charSequenceArray0[3] = (CharSequence) "";
      Object[] objectArray0 = new Object[8];
      objectArray0[0] = (Object) class0;
      Object object0 = new Object();
      Object object1 = new Object();
      String string4 = StringUtils.join(objectArray0, "");
      String string5 = StringUtils.join((Object[]) charSequenceArray0);
      StringUtils stringUtils0 = new StringUtils();
      Stack<CharBuffer> stack0 = new Stack<CharBuffer>();
      Stack<CharBuffer> stack1 = new Stack<CharBuffer>();
      CharBuffer charBuffer0 = CharBuffer.allocate(57);
      boolean boolean0 = stack1.add(charBuffer0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // Index: 4096
      stack1.listIterator(4096);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test76_dup2()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[1];
      Object object0 = new Object();
      objectArray0[0] = object0;
      String string0 = StringUtils.join(objectArray0, (String) null);
      String string1 = "Array and element cannot both be null";
      String string2 = StringUtils.left("Array and element cannot both be null", 0);
      String string3 = StringUtils.swapCase("sR'vS@s}$(s0knw");
      String string4 = StringUtils.uncapitalize("Cannot store ");
      PriorityQueue<CharBuffer> priorityQueue0 = null;
      priorityQueue0 = new PriorityQueue<CharBuffer>(0, (Comparator<? super CharBuffer>) null);
    }

public void test1666()  throws Throwable  {
    try {
      String[] stringArray0 = StringUtils.split("", 'J');
      String string0 = StringUtils.mid("", 0, 0);
      boolean boolean0 = StringUtils.isNotBlank("");
      String string1 = "toC%ltLr&?p^)fizoZqDtU|XV";
      String[] stringArray1 = StringUtils.split("", "toC%ltLr&?p^)fizoZqDtU|XV");
      String string2 = StringUtils.deleteWhitespace("A%etN/ZO4IM@m7h{4");
      String string3 = StringUtils.swapCase(" in an array of ");
      boolean boolean1 = StringUtils.contains((CharSequence) " IN AN ARRAY OF ", (CharSequence) "A%etN/ZO4IM@m7h{4");
      String string4 = StringUtils.join_original((Object[]) stringArray0);
      Stack<CharBuffer> stack0 = new Stack<CharBuffer>();
      ArrayDeque<CharBuffer> arrayDeque0 = new ArrayDeque<CharBuffer>();
      Stack<CharBuffer> stack1 = new Stack<CharBuffer>();
      HashSet<CharBuffer> hashSet0 = new HashSet<CharBuffer>();
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap((CharSequence) "", 9998, 194);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1638()  throws Throwable  {
    try {
      String string0 = StringUtils.trimToEmpty(" is less than 0: ");
      String string1 = StringUtils.upperCase("is less than 0:");
      String[] stringArray0 = StringUtils.split("is less than 0:", "toC%ltLr&?p^)fizoZqDtU|XV", 1);
      String string2 = StringUtils.join((Object[]) stringArray0, "toC%ltLr&?p^)fizoZqDtU|XV");
      String string3 = "\\u00";
      String string4 = StringUtils.rightPad(" ", (-754), string3);
      String string5 = StringUtils.right("", 13);
      String string6 = StringUtils.substringBetween("-Dd2}p}OHNBP&wlVnG#", "", "-Dd2}p}

public void test1638()  throws Throwable  {
    try {
      String string0 = StringUtils.trimToEmpty(" is less than 0: ");
      String string1 = StringUtils.upperCase("is less than 0:");
      String[] stringArray0 = StringUtils.split("is less than 0:", "toC%ltLr&?p^)fizoZqDtU|XV", 1);
      String string2 = StringUtils.join((Object[]) stringArray0, "toC%ltLr&?p^)fizoZqDtU|XV");
      String string3 = "\\u00";
      String string4 = StringUtils.rightPad(" ", (-754), string3);
      String string5 = StringUtils.right("", 13);
      String string6 = StringUtils.substringBetween("-Dd2}p}

public void test68()  throws Throwable  {
    try {
      String string0 = StringUtils.trimToEmpty("");
      String string1 = StringUtils.capitalize("");
      String string2 = "\\u00";
      String string3 = StringUtils.replaceOnce("", string2, "");
      String string4 = StringUtils.substringBetween("Cannot store ", string2);
      String string5 = StringUtils.substringBefore("VoPK", "");
      String string6 = StringUtils.capitalize("Cannot store ");
      String string7 = StringUtils.trimToEmpty("");
      String string8 = StringUtils.upperCase("");
      String[] stringArray0 = StringUtils.split("", "", 1002);
      String string9 = StringUtils.join((Object[]) stringArray0, " ");
      String string10 = StringUtils.rightPad("", 0, "");
      String string11 = StringUtils.right("", (-1357));
      String string12 = StringUtils.substringBetween(string2, " SX,}X++gM", "");
      String string13 = StringUtils.join((Object[]) stringArray0, 'z');
      String string14 = StringUtils.normalizeSpace((String) null);
      int int0 = StringUtils.indexOfDifference((CharSequence[]) stringArray0);
      boolean boolean0 = StringUtils.endsWith("", "");
      String string15 = StringUtils.stripToEmpty("");
      boolean boolean1 = StringUtils.isAlphaSpace(string2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Minimum abbreviation width is 4
      StringUtils.abbreviate("\"+w-{hmA&94]vH", (-1357));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test66()  throws Throwable  {
    try {
      Locale.FilteringMode[] locale_FilteringModeArray0 = new Locale.FilteringMode[4];
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.EXTENDED_FILTERING;
      locale_FilteringModeArray0[0] = locale_FilteringMode0;
      Locale.FilteringMode locale_FilteringMode1 = Locale.FilteringMode.REJECT_EXTENDED_RANGES;
      locale_FilteringModeArray0[1] = locale_FilteringMode1;
      Locale.FilteringMode locale_FilteringMode2 = Locale.FilteringMode.EXTENDED_FILTERING;
      locale_FilteringModeArray0[2] = locale_FilteringMode2;
      Locale.FilteringMode locale_FilteringMode3 = Locale.FilteringMode.EXTENDED_FILTERING;
      locale_FilteringModeArray0[3] = locale_FilteringMode3;
      String string0 = StringUtils.join(locale_FilteringModeArray0);
      boolean boolean0 = StringUtils.contains((CharSequence) "EXTENDED_FILTERINGREJECT_EXTENDED_RANGESEXTENDED_FILTERINGEXTENDED_FILTERING", (CharSequence) "EXTENDED_FILTERINGREJECT_EXTENDED_RANGESEXTENDED_FILTERINGEXTENDED_FILTERING");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Minimum abbreviation width is 4
      StringUtils.abbreviate("EXTENDED_FILTERINGREJECT_EXTENDED_RANGESEXTENDED_FILTERINGEXTENDED_FILTERING", 8192, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1009()  throws Throwable  {
    try {
      CharSequence[] charSequenceArray0 = new CharSequence[3];
      String string0 = StringUtils.removeEnd("IllegalAccessException occurred", "IllegalAccessException occurred");
      charSequenceArray0[0] = (CharSequence) "";
      Locale.Category[] locale_CategoryArray0 = new Locale.Category[5];
      Locale.Category locale_Category0 = Locale.Category.DISPLAY;
      locale_CategoryArray0[0] = locale_Category0;
      Locale.Category locale_Category1 = Locale.Category.DISPLAY;
      locale_CategoryArray0[1] = locale_Category1;
      String[] stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("", "sun.text.Normalizer", 0);
      String string1 = StringUtils.repeat("sun.text.Normalizer", "IllegalAccessException occurred", 0);
      boolean boolean0 = StringUtils.endsWithAny("", charSequenceArray0);
      String string2 = StringUtils.stripAccents("sun.text.Normalizer");
      String string3 = StringUtils.join((Object[]) stringArray0, "sun.text.Normalizer");
      String string4 = StringUtils.uncapitalize("");
      int int0 = StringUtils.lastIndexOf((CharSequence) "", (CharSequence) "sun.text.Normalizer");
      // Undeclared exception: java.lang.NegativeArraySizeException
      // no message in exception (getMessage() returned null)
      StringUtils.repeat('q', (-2119));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test961()  throws Throwable  {
    try {
      String string0 = "lGF%)7:K7\\&$h+%";
      String string1 = StringUtils.chop("lGF%)7:K7&$h+%");
      String string2 = StringUtils.rightPad("Jrm3V0=wKIM}G", 16, 'w');
      Object[] objectArray0 = new Object[1];
      objectArray0[0] = (Object) "lGF%)7:K7&$h+";
      String string3 = "";
      String string4 = StringUtils.join(objectArray0, "");
      String string5 = StringUtils.join(objectArray0, 'z');
      String string6 = StringUtils.abbreviate((String) null, 16);
      String string7 = StringUtils.chop("");
      int int0 = 3281;
      CharBuffer charBuffer0 = CharBuffer.allocate(16);
      CharBuffer charBuffer1 = StringUtils.defaultIfBlank(charBuffer0, charBuffer0);
      String string8 = "NFD";
      char[] charArray0 = new char[0];
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      charBuffer0.put(charArray0, 1, (-1));
    }

public void test66_dup1()  throws Throwable  {
    try {
      String string0 = StringUtils.chop("lGF%)7:K7&$h+%");
      String string1 = StringUtils.rightPad("Jrm3V0=wKIM}G", 16, 'w');
      Object[] objectArray0 = new Object[1];
      objectArray0[0] = (Object) "lGF%)7:K7&$h+";
      String string2 = "";
      String string3 = StringUtils.join(objectArray0, "");
      String string4 = StringUtils.join(objectArray0, 'z');
      String string5 = StringUtils.abbreviate((String) null, 16);
      String string6 = StringUtils.chop("");
      int int0 = (-1);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap((CharSequence) "", (-1), 3281);
    }

public void test28_dup1()  throws Throwable  {
    try {
      StringUtils stringUtils0 = new StringUtils();
      Object[] objectArray0 = new Object[0];
      String string0 = StringUtils.join(objectArray0, 'O');
      CharBuffer[] charBufferArray0 = new CharBuffer[9];
      char[] charArray0 = new char[4];
      charArray0[0] = 'O';
      charArray0[1] = 'O';
      charArray0[2] = 'O';
      charArray0[3] = 'O';
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap(charArray0, (-1), (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1285_dup1()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[2];
      Object object0 = new Object();
      objectArray0[0] = object0;
      Object object1 = new Object();
      Object object2 = new Object();
      String string0 = StringUtils.join(objectArray0, 'c');
      CharBuffer charBuffer0 = CharBuffer.wrap((CharSequence) "java.lang.Object@3ef85debc");
      CharBuffer charBuffer1 = CharBuffer.wrap((CharSequence) "java.lang.Object@3ef85debc");
      // Undeclared exception: java.nio.ReadOnlyBufferException
      // no message in exception (getMessage() returned null)
      charBuffer1.append((CharSequence) charBuffer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test52_dup2()  throws Throwable  {
    try {
      String string0 = StringUtils.chop("");
      String string1 = "";
      String string2 = ", '";
      String string3 = StringUtils.removeStart("", ", '");
      int int0 = StringUtils.ordinalIndexOf("", "", 0);
      char char0 = 'v';
      String string4 = StringUtils.reverseDelimited("", 'v');
      int int1 = StringUtils.indexOf((CharSequence) ", '", (CharSequence) "");
      boolean boolean0 = StringUtils.startsWithIgnoreCase("", "");
      Object[] objectArray0 = new Object[6];
      objectArray0[0] = (Object) ", '";
      objectArray0[1] = (Object) "";
      objectArray0[2] = (Object) "";
      objectArray0[3] = (Object) "";
      objectArray0[4] = (Object) "";
      Object object0 = new Object();
      objectArray0[5] = object0;
      String string5 = StringUtils.join(objectArray0, 'v');
      CharBuffer charBuffer0 = CharBuffer.wrap((CharSequence) "");
      // Undeclared exception: java.nio.ReadOnlyBufferException
      // no message in exception (getMessage() returned null)
      charBuffer0.append((CharSequence) ", '");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test76_dup3()  throws Throwable  {
    try {
      Locale.FilteringMode[] locale_FilteringModeArray0 = new Locale.FilteringMode[1];
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.AUTOSELECT_FILTERING;
      locale_FilteringModeArray0[0] = locale_FilteringMode0;
      String string0 = StringUtils.join(locale_FilteringModeArray0);
      int int0 = 2200;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Minimum abbreviation width is 4
      StringUtils.abbreviate("AUTOSELECT_FILTERING", 2200, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2195()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[1];
      String string0 = StringUtils.stripToNull("decompose");
      String string1 = StringUtils.join(objectArray0, "RauNs}WFnt", (-3475), (-3475));
      CharSequence charSequence0 = StringUtils.defaultIfBlank((CharSequence) "", (CharSequence) "RauNs}

public void test1227()  throws Throwable  {
    try {
      String string0 = "_*C%.";
      String string1 = StringUtils.abbreviateMiddle("clone", "_*C%.", 2085);
      String string2 = StringUtils.chomp("_*C%.");
      boolean boolean0 = StringUtils.isAlphaSpace("_*C%.");
      CharBuffer[] charBufferArray0 = new CharBuffer[0];
      String string3 = StringUtils.join_original(charBufferArray0);
      boolean boolean1 = StringUtils.isNumericSpace("_*C%.");
      String string4 = StringUtils.join((Object[]) charBufferArray0);
      String string5 = StringUtils.right("", 2085);
      boolean boolean2 = StringUtils.contains((CharSequence) "", (CharSequence) "");
      int int0 = 0;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Minimum abbreviation width is 4
      StringUtils.abbreviate("_*C%.", 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup1()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[1];
      Object object0 = new Object();
      objectArray0[0] = object0;
      String string0 = StringUtils.join(objectArray0, '&');
      boolean boolean0 = StringUtils.isBlank("java.lang.Object@14485b9f");
      boolean boolean1 = StringUtils.isAlphanumeric((CharSequence) null);
      String string1 = StringUtils.removeStartIgnoreCase("java.lang.Object@14485b9f", ">|G-cC\"=9@[X6e");
      boolean boolean2 = StringUtils.isAlphaSpace(">|G-cC\"=9@[X6e");
      int int0 = StringUtils.ordinalIndexOf("java.lang.Object@14485b9f", ">|G-cC\"=9@[X6e", 1945);
      String string2 = StringUtils.stripAccents(" ");
      String[] stringArray0 = StringUtils.split(" FFW=L>Wxfq", " FFW=L>Wxfq");
      boolean boolean3 = StringUtils.isAllLowerCase("java.lang.Object@14485b9f");
      ArrayDeque<Object> arrayDeque0 = new ArrayDeque<Object>();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      arrayDeque0.add((Object) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2263()  throws Throwable  {
    try {
      String string0 = StringUtils.substringBeforeLast("", "");
      String string1 = StringUtils.abbreviateMiddle("TimeToLive of ", "", (-1878));
      Object[] objectArray0 = new Object[7];
      objectArray0[1] = (Object) "TimeToLive of ";
      objectArray0[2] = (Object) "TimeToLive of ";
      String string2 = StringUtils.join(objectArray0, 'd');
      String string3 = StringUtils.join(objectArray0, (String) null, (-1878), (-1878));
      String string4 = StringUtils.join(objectArray0, '#');
      CharBuffer charBuffer0 = CharBuffer.wrap((CharSequence) "");
      String string5 = StringUtils.join(objectArray0, "TimeToLive of ");
      CharBuffer charBuffer1 = CharBuffer.wrap((CharSequence) "#TimeToLive of #TimeToLive of ####");
      // Undeclared exception: java.lang.IllegalArgumentException
      // no message in exception (getMessage() returned null)
      CharBuffer.allocate((-1878));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1833()  throws Throwable  {
    try {
      String[] stringArray0 = StringUtils.splitByWholeSeparator("d6mIg@(;diAg+|AL", "d6mIg@(;diAg+|AL");
      String string0 = StringUtils.deleteWhitespace("78=-");
      String string1 = StringUtils.join((Object[]) stringArray0, "78=-", (-131), (-3584));
      String string2 = StringUtils.repeat("d6mIg@(;diAg+|AL", "d6mIg@(;diAg+|AL", (-298));
      String string3 = StringUtils.replaceEachRepeatedly("org.apache.commons.lang3.CharSequenceUtilsThe Character must not be null", stringArray0, stringArray0);
      String string4 = StringUtils.removeStart("", " 8H`zeghhW");
      String string5 = StringUtils.deleteWhitespace("org.apache.commons.lang3.CharSequenceUtilsThe Character must not be null");
      boolean boolean0 = StringUtils.equalsIgnoreCase("", "org.apache.commons.lang3.CharSequenceUtilsThe Character must not be null");
      Object[] objectArray0 = new Object[1];
      objectArray0[0] = (Object) "Array and element cannot bothsbe nullK^C@.|j";
      String string6 = "K\"y#";
      String string7 = StringUtils.join(objectArray0, "K\"y#");
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap((CharSequence) "d6mIg@(;diAg+|AL", 1148, (-3584));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1333()  throws Throwable  {
    try {
      String string0 = "d6mIg@(;diAg+|AL";
      String[] stringArray0 = StringUtils.splitByWholeSeparator("d6mIg@(;diAg+|AL", "d6mIg@(;diAg+|AL");
      String string1 = StringUtils.deleteWhitespace("78=-");
      String string2 = StringUtils.join((Object[]) stringArray0, "78=-", (-131), (-3584));
      String string3 = StringUtils.repeat("d6mIg@(;diAg+|AL", "d6mIg@(;diAg+|AL", (-298));
      String string4 = StringUtils.replaceEachRepeatedly("org.apache.commons.lang3.CharSequenceUtilsThe Character must not be null", stringArray0, stringArray0);
      String string5 = StringUtils.removeStart("", " 8H`zeghhW");
      String string6 = StringUtils.deleteWhitespace("org.apache.commons.lang3.CharSequenceUtilsThe Character must not be null");
      boolean boolean0 = StringUtils.equalsIgnoreCase("", "org.apache.commons.lang3.CharSequenceUtilsThe Character must not be null");
      Object[] objectArray0 = new Object[1];
      objectArray0[0] = (Object) "Array and element cannot bothsbe nullK^C@.|j";
      String string7 = StringUtils.join(objectArray0, "K\"y#");
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap((CharSequence) "d6mIg@(;diAg+|AL", 1148, (-3584));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1261()  throws Throwable  {
    try {
      CharSequence[] charSequenceArray0 = new CharSequence[2];
      charSequenceArray0[0] = null;
      charSequenceArray0[1] = null;
      int int0 = StringUtils.indexOfAny((CharSequence) null, charSequenceArray0);
      String string0 = "s\"N,";
      boolean boolean0 = StringUtils.containsOnly(charSequenceArray0[1], "s\"N,");
      String string1 = "The character ";
      String string2 = StringUtils.substringAfter("s\"N,", "The character ");
      char char0 = 'a';
      String string3 = StringUtils.join((Object[]) charSequenceArray0, 'a');
      Vector<Object> vector0 = new Vector<Object>();
      Vector<Object> vector1 = new Vector<Object>();
      Object object0 = new Object();
      int int1 = 28;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap((CharSequence) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test986()  throws Throwable  {
    try {
      CharSequence[] charSequenceArray0 = new CharSequence[2];
      charSequenceArray0[0] = null;
      charSequenceArray0[1] = null;
      int int0 = StringUtils.indexOfAny((CharSequence) null, charSequenceArray0);
      boolean boolean0 = StringUtils.containsOnly(charSequenceArray0[1], "s\"N,");
      String string0 = StringUtils.substringAfter("s\"N,", "The character ");
      char char0 = 'a';
      String string1 = StringUtils.join((Object[]) charSequenceArray0, 'a');
      Vector<Object> vector0 = new Vector<Object>();
      Vector<Object> vector1 = new Vector<Object>();
      Object object0 = new Object();
      int int1 = 28;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap((CharSequence) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test435()  throws Throwable  {
    try {
      String string0 = StringUtils.repeat("9_+b<!\"]1|", "C", 0);
      String string1 = StringUtils.substringAfter("?l%Xp", "w2veBF=Ws\"Jb");
      Object[] objectArray0 = new Object[0];
      String string2 = StringUtils.join(objectArray0, "5CtM/;");
      int int0 = (-110);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Minimum abbreviation width is 4
      StringUtils.abbreviate("5CtM/;", (-110));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1260()  throws Throwable  {
    try {
      String string0 = "";
      String string1 = StringUtils.swapCase("");
      Object object0 = new Object();
      Object[] objectArray0 = new Object[3];
      objectArray0[0] = (Object) "";
      objectArray0[1] = object0;
      objectArray0[2] = (Object) "";
      String string2 = StringUtils.join(objectArray0, 'O');
      Vector<Object> vector0 = new Vector<Object>();
      int int0 = StringUtils.indexOfIgnoreCase((CharSequence) "Ojava.lang.Object@534ab4e2O", (CharSequence) "Ojava.lang.Object@534ab4e2O");
      String string3 = StringUtils.abbreviateMiddle("", "", 0);
      boolean boolean0 = StringUtils.isNumericSpace("");
      int int1 = StringUtils.indexOf((CharSequence) "", 0);
      char[] charArray0 = new char[9];
      charArray0[0] = 'O';
      charArray0[1] = 'O';
      charArray0[2] = 'O';
      charArray0[3] = ';';
      charArray0[4] = 'O';
      charArray0[5] = '?';
      charArray0[6] = 'O';
      charArray0[7] = 'O';
      charArray0[8] = 'O';
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap(charArray0, (-2153), 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test484()  throws Throwable  {
    try {
      CharSequence[] charSequenceArray0 = new CharSequence[2];
      charSequenceArray0[0] = null;
      charSequenceArray0[1] = null;
      int int0 = StringUtils.indexOfAny((CharSequence) null, charSequenceArray0);
      boolean boolean0 = StringUtils.containsOnly(charSequenceArray0[1], "s\"N,");
      String string0 = StringUtils.substringAfter("s\"N,", "The character ");
      String string1 = StringUtils.join((Object[]) charSequenceArray0, 'a');
      Vector<Object> vector0 = new Vector<Object>();
      Vector<Object> vector1 = new Vector<Object>();
      Object object0 = new Object();
      char[] charArray0 = new char[5];
      charArray0[0] = 'a';
      charArray0[1] = 'a';
      charArray0[2] = 'a';
      charArray0[3] = 'a';
      charArray0[4] = 'a';
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap(charArray0, (-2153), (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test40()  throws Throwable  {
    try {
      String string0 = StringUtils.capitalize("8:q[");
      char[] charArray0 = new char[0];
      int int0 = StringUtils.indexOfAny((CharSequence) "8:q[", charArray0);
      String string1 = StringUtils.substringBetween("5CtM/;", "The Character must not be null", "5CtM/;");
      String string2 = StringUtils.strip("The Character must not be null");
      String[] stringArray0 = StringUtils.splitByWholeSeparatorPreserveAllTokens("The Character must not be null", "sun.text.Normalizer", (-1));
      int int1 = StringUtils.indexOf((CharSequence) "The Character must not be null", (CharSequence) "8:q[");
      String string3 = StringUtils.normalizeSpace("The Character must not be null");
      String string4 = StringUtils.difference("The Character must not be null", "The Character must not be null");
      String string5 = StringUtils.substringAfter((String) null, "sun.text.Normalizer");
      String string6 = StringUtils.join((Object[]) stringArray0, "5CtM/;");
      boolean boolean0 = StringUtils.equals((CharSequence) "8:q[", (CharSequence) null);
      String string7 = StringUtils.chomp("5CtM/;", "The Character must not be null");
      String string8 = StringUtils.join((Object[]) stringArray0);
      String string9 = StringUtils.leftPad((String) null, (-1), 'U');
      CharBuffer[] charBufferArray0 = new CharBuffer[3];
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap(charArray0, 0, (-3113));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2054()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[6];
      Object object0 = new Object();
      objectArray0[0] = object0;
      Object object1 = new Object();
      objectArray0[1] = object1;
      Object object2 = new Object();
      objectArray0[2] = object2;
      Object object3 = new Object();
      objectArray0[3] = object1;
      Object object4 = new Object();
      objectArray0[4] = object4;
      Object object5 = new Object();
      String string0 = StringUtils.join(objectArray0, "Index: ", 1443, (-1772));
      Class<Locale.FilteringMode> class0 = Locale.FilteringMode.class;
      ServiceLoader<Locale.FilteringMode> serviceLoader0 = ServiceLoader.load(class0);
      Iterator<Locale.FilteringMode> iterator0 = serviceLoader0.iterator();
      String string1 = StringUtils.join(iterator0, "Index: ");
      int int0 = StringUtils.lastIndexOf((CharSequence) "Index: ", (CharSequence) "");
      boolean boolean0 = StringUtils.isNumericSpace("");
      String[] stringArray0 = StringUtils.splitByWholeSeparator("", (String) null);
      String string2 = StringUtils.strip("IllegalAccessException occurred");
      String string3 = StringUtils.chomp((String) null, (String) null);
      String string4 = StringUtils.trimToNull("4N");
      // Undeclared exception: java.lang.NegativeArraySizeException
      // no message in exception (getMessage() returned null)
      StringUtils.repeat('(', (-1165));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1212()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[2];
      String string0 = StringUtils.join(objectArray0, "m#jCJ|?+<[M`b]?m.n#");
      CharBuffer charBuffer0 = CharBuffer.wrap((CharSequence) "m#jCJ|?+<[M`b]?m.n#");
      char[] charArray0 = new char[1];
      charArray0[0] = '>';
      // Undeclared exception: java.nio.ReadOnlyBufferException
      // no message in exception (getMessage() returned null)
      charBuffer0.put(charArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1455()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[0];
      String string0 = StringUtils.join(objectArray0);
      String[] stringArray0 = StringUtils.split("Strings must not be null", '_');
      boolean boolean0 = StringUtils.endsWithAny("IllegalArgumentException occurred", stringArray0);
      boolean boolean1 = StringUtils.endsWithAny("Strings must not be null", stringArray0);
      ArrayList<Locale.LanguageRange> arrayList0 = new ArrayList<Locale.LanguageRange>();
      ArrayDeque<Locale> arrayDeque0 = new ArrayDeque<Locale>();
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      Vector<Locale> vector0 = new Vector<Locale>();
      Locale locale0 = Locale.lookup(arrayList0, arrayDeque0);
      String string1 = "\\u0";
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      StringUtils.lowerCase(string1, (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test741()  throws Throwable  {
    try {
      HashSet<CharBuffer> hashSet0 = new HashSet<CharBuffer>();
      Object[] objectArray0 = new Object[2];
      String string0 = "&;T1V)Sx=43FQ<F^.n";
      String string1 = StringUtils.substringBetween("&=", "&;T1V)Sx=43FQ<F^.n");
      String string2 = "]~R[N\\'tH?+`BRg|c)=";
      String string3 = StringUtils.stripToNull("]~R[N'tH?+`BRg|c)=");
      String string4 = StringUtils.join(objectArray0);
      String[] stringArray0 = StringUtils.split("IllegalArgumentException occurred", 'K');
      boolean boolean0 = StringUtils.endsWithAny("&;T1V)Sx=43FQ<F^.n", stringArray0);
      boolean boolean1 = StringUtils.endsWithAny("&=", stringArray0);
      ArrayList<Locale.LanguageRange> arrayList0 = new ArrayList<Locale.LanguageRange>();
      ArrayDeque<Locale> arrayDeque0 = new ArrayDeque<Locale>();
      LinkedList<Locale.LanguageRange> linkedList0 = new LinkedList<Locale.LanguageRange>();
      Vector<Locale> vector0 = new Vector<Locale>();
      Locale locale0 = Locale.lookup(linkedList0, vector0);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      StringUtils.lowerCase("h-", (Locale) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14_dup3()  throws Throwable  {
    try {
      HashSet<CharBuffer> hashSet0 = new HashSet<CharBuffer>();
      Object[] objectArray0 = new Object[2];
      objectArray0[0] = (Object) hashSet0;
      objectArray0[1] = (Object) hashSet0;
      String string0 = StringUtils.join(objectArray0, "m#jCJ|?+<[M`b]?m.n#");
      CharBuffer charBuffer0 = CharBuffer.wrap((CharSequence) "[]m#jCJ|?+<[M`b]?m.n#[]");
      char[] charArray0 = new char[1];
      charArray0[0] = '>';
      // Undeclared exception: java.nio.ReadOnlyBufferException
      // no message in exception (getMessage() returned null)
      charBuffer0.put(charArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test54()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[1];
      Object object0 = new Object();
      objectArray0[0] = object0;
      String string0 = StringUtils.join(objectArray0);
      String string1 = StringUtils.upperCase("java.lang.Object@1f33eba");
      String string2 = StringUtils.uncapitalize("JAVA.LANG.OBJECT@1F33EBA");
      boolean boolean0 = StringUtils.equalsIgnoreCase("jAVA.LANG.OBJECT@1F33EBA", "java.lang.Object@1f33eba");
      String string3 = StringUtils.abbreviateMiddle("jAVA.LANG.OBJECT@1F33EBA", "jAVA.LANG.OBJECT@1F33EBA", 0);
      String string4 = StringUtils.strip("...");
      boolean boolean1 = StringUtils.isAllLowerCase("...");
      String[] stringArray0 = StringUtils.splitByCharacterType("jAVA.LANG.OBJECT@1F33EBA");
      int int0 = StringUtils.length("...");
      HashSet<Object> hashSet0 = null;
      hashSet0 = new HashSet<Object>(3, (-2388.82F));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1785()  throws Throwable  {
    try {
      String string0 = StringUtils.substringBefore((String) null, (String) null);
      CharSequence[] charSequenceArray0 = new CharSequence[6];
      charSequenceArray0[0] = (CharSequence) null;
      charSequenceArray0[2] = (CharSequence) null;
      charSequenceArray0[3] = (CharSequence) null;
      charSequenceArray0[4] = (CharSequence) null;
      charSequenceArray0[5] = (CharSequence) null;
      int int0 = StringUtils.lastIndexOfAny((CharSequence) null, charSequenceArray0);
      String string1 = StringUtils.replaceChars((String) null, '', 'e');
      String string2 = StringUtils.join((Object[]) charSequenceArray0, (String) null);
      String[] stringArray0 = StringUtils.substringsBetween("S", "tkkZ69@z9LwPu", "...");
      String string3 = StringUtils.join((Object[]) charSequenceArray0, '');
      String string4 = "Exception cloning Cloneable type ";
      String string5 = StringUtils.replaceChars("Exception cloning Cloneable type ", 'e', 't');
      char[] charArray0 = new char[6];
      charArray0[0] = '';
      charArray0[1] = '';
      charArray0[2] = 'e';
      charArray0[3] = '';
      String string6 = StringUtils.join((Object[]) charSequenceArray0, 'e');
      String string7 = StringUtils.replaceChars((String) null, '|', 'p');
      StringUtils stringUtils0 = new StringUtils();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap((CharSequence) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1286()  throws Throwable  {
    try {
      String string0 = StringUtils.rightPad("NFD", (-1904), 'G');
      int int0 = StringUtils.ordinalIndexOf("NFD", "NFD", 2374);
      Object[] objectArray0 = new Object[1];
      objectArray0[0] = (Object) "NFD";
      String string1 = StringUtils.join(objectArray0, "NFD", (-1904), (-1904));
      boolean boolean0 = StringUtils.isWhitespace("NFD");
      boolean boolean1 = StringUtils.endsWith((CharSequence) null, (CharSequence) null);
      String string2 = StringUtils.substringBefore("NFD", "");
      boolean boolean2 = StringUtils.isNumericSpace("");
      String string3 = StringUtils.stripToEmpty("");
      boolean boolean3 = StringUtils.isNumeric("wJ@rb]$lna");
      String[] stringArray0 = StringUtils.splitByWholeSeparator("49nPy'J", "NFD");
      String string4 = StringUtils.join((Object[]) stringArray0, "", 1352, 2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Threshold must not be negative
      StringUtils.getLevenshteinDistance((CharSequence) "wJ@rb]$lna", (CharSequence) "wJ@rb]$lna", (-1904));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1229()  throws Throwable  {
    try {
      String string0 = StringUtils.chomp("");
      Locale.FilteringMode locale_FilteringMode0 = Locale.FilteringMode.REJECT_EXTENDED_RANGES;
      Locale.FilteringMode locale_FilteringMode1 = Locale.FilteringMode.MAP_EXTENDED_RANGES;
      Locale.FilteringMode[] locale_FilteringModeArray0 = new Locale.FilteringMode[3];
      locale_FilteringModeArray0[0] = locale_FilteringMode0;
      locale_FilteringModeArray0[1] = locale_FilteringMode1;
      locale_FilteringModeArray0[2] = locale_FilteringMode1;
      String string1 = StringUtils.join(locale_FilteringModeArray0);
      int int0 = StringUtils.indexOfDifference((CharSequence) "", (CharSequence) "");
      String string2 = StringUtils.difference("The Array must not be null", "-BMz");
      String string3 = StringUtils.chomp((String) null);
      String string4 = StringUtils.join_original((Object[]) locale_FilteringModeArray0);
      String[] stringArray0 = new String[1];
      stringArray0[0] = "REJECT_EXTENDED_RANGESMAP_EXTENDED_RANGESMAP_EXTENDED_RANGES";
      String[] stringArray1 = new String[9];
      stringArray1[0] = "-BMz";
      stringArray1[1] = "-BMz";
      stringArray1[2] = "3<]m&ZFTz&5j";
      stringArray1[3] = "-BMz";
      stringArray1[4] = "REJECT_EXTENDED_RANGESMAP_EXTENDED_RANGESMAP_EXTENDED_RANGES";
      stringArray1[5] = "REJECT_EXTENDED_RANGESMAP_EXTENDED_RANGESMAP_EXTENDED_RANGES";
      stringArray1[6] = "";
      stringArray1[7] = "REJECT_EXTENDED_RANGESMAP_EXTENDED_RANGESMAP_EXTENDED_RANGES";
      stringArray1[8] = "WVyA/";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Search and Replace array lengths don't match: 1 vs 9
      StringUtils.replaceEach("REJECT_EXTENDED_RANGESMAP_EXTENDED_RANGESMAP_EXTENDED_RANGES", stringArray0, stringArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test702()  throws Throwable  {
    try {
      String string0 = StringUtils.substringBefore((String) null, (String) null);
      CharSequence[] charSequenceArray0 = new CharSequence[6];
      charSequenceArray0[0] = (CharSequence) null;
      charSequenceArray0[2] = (CharSequence) null;
      charSequenceArray0[3] = (CharSequence) null;
      charSequenceArray0[4] = (CharSequence) null;
      charSequenceArray0[5] = (CharSequence) null;
      int int0 = StringUtils.lastIndexOfAny((CharSequence) null, charSequenceArray0);
      String string1 = StringUtils.replaceChars((String) null, '', 'e');
      String string2 = StringUtils.join((Object[]) charSequenceArray0, (String) null);
      String[] stringArray0 = StringUtils.substringsBetween("S", "tkkZ69@z9LwPu", "...");
      String string3 = StringUtils.join((Object[]) charSequenceArray0, '');
      String string4 = StringUtils.replaceChars("Exception cloning Cloneable type ", 'e', 't');
      StringUtils stringUtils0 = new StringUtils();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap(charSequenceArray0[0]);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test396()  throws Throwable  {
    try {
      String string0 = "\\u000";
      String string1 = StringUtils.defaultString("hTPeu,%\":", "F=j$%Lj;M?,");
      CharSequence[] charSequenceArray0 = new CharSequence[6];
      charSequenceArray0[0] = (CharSequence) "hTPeu,%\":";
      charSequenceArray0[1] = (CharSequence) string0;
      charSequenceArray0[2] = (CharSequence) string0;
      charSequenceArray0[3] = (CharSequence) string0;
      charSequenceArray0[4] = (CharSequence) "hTPeu,%\":";
      charSequenceArray0[5] = (CharSequence) "F=j$%Lj;M?,";
      int int0 = StringUtils.lastIndexOfAny(string0, charSequenceArray0);
      String string2 = StringUtils.trim("!Zor");
      boolean boolean0 = StringUtils.isAlphaSpace("!Zor");
      String string3 = StringUtils.substringBefore("H|", "u");
      boolean boolean1 = StringUtils.isNumericSpace("H|");
      String string4 = StringUtils.stripToEmpty("wJ@rb]$lna");
      boolean boolean2 = StringUtils.isNumeric("F=j$%Lj;M?,");
      String[] stringArray0 = StringUtils.splitByWholeSeparator("]H3o#:Dqh~k:", " vs ");
      Object[] objectArray0 = new Object[2];
      charSequenceArray0[2] = (CharSequence) "!Zor";
      objectArray0[1] = (Object) charSequenceArray0[5];
      String string5 = StringUtils.join(objectArray0, "=z}d#.^~KFAW7-:I", 0, 2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Threshold must not be negative
      StringUtils.getLevenshteinDistance((CharSequence) "=z}

public void test20()  throws Throwable  {
    try {
      String string0 = StringUtils.rightPad("NFD", (-1904), 'G');
      int int0 = StringUtils.ordinalIndexOf("NFD", "NFD", 2374);
      Object[] objectArray0 = new Object[1];
      objectArray0[0] = (Object) "NFD";
      String string1 = StringUtils.join(objectArray0, "NFD", (-1904), (-1904));
      boolean boolean0 = StringUtils.isWhitespace("NFD");
      CharSequence charSequence0 = null;
      boolean boolean1 = StringUtils.endsWith((CharSequence) null, (CharSequence) null);
      Stack<Object> stack0 = new Stack<Object>();
      String string2 = StringUtils.join((Iterable<?>) stack0, "NFD");
      Collection<Object> collection0 = null;
      // Undeclared exception: java.util.EmptyStackException
      // no message in exception (getMessage() returned null)
      stack0.pop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2651()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[0];
      String string0 = StringUtils.join(objectArray0, ";nAnE)");
      String string1 = StringUtils.removeStart(";nAnE)", "");
      CharSequence[] charSequenceArray0 = new CharSequence[5];
      charSequenceArray0[0] = (CharSequence) "|h0vA}]N-d";
      charSequenceArray0[1] = (CharSequence) ";nAnE)";
      charSequenceArray0[2] = (CharSequence) "|h0vA}

public void test2580()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[4];
      Object object0 = new Object();
      objectArray0[2] = object0;
      Object object1 = new Object();
      objectArray0[1] = object1;
      Object object2 = new Object();
      String string0 = StringUtils.join(objectArray0, 'W');
      String string1 = StringUtils.stripToEmpty("Wjava.lang.Object@33c37970Wjava.lang.Object@62389ecbW");
      int int0 = StringUtils.ordinalIndexOf("Wjava.lang.Object@33c37970Wjava.lang.Object@62389ecbW", "Wjava.lang.Object@33c37970Wjava.lang.Object@62389ecbW", 36);
      String string2 = StringUtils.stripEnd("Wjava.lang.Object@33c37970Wjava.lang.Object@62389ecbW", (String) null);
      boolean boolean0 = StringUtils.isBlank("Wjava.lang.Object@33c37970Wjava.lang.Object@62389ecbW");
      String string3 = StringUtils.difference("Wjava.lang.Object@33c37970Wjava.lang.Object@62389ecbW", (String) null);
      String string4 = StringUtils.swapCase((String) null);
      String string5 = StringUtils.join(objectArray0, 'S', (-1), (-1));
      String string6 = StringUtils.substring("?;tyB01(?Pl~C5HMI5*", 1164, (-2830));
      TreeSet<Locale> treeSet0 = new TreeSet<Locale>();
      Locale locale0 = Locale.KOREAN;
      String string7 = locale0.getDisplayLanguage();
      // Undeclared exception: java.lang.ClassCastException
      // java.util.Locale cannot be cast to java.lang.Comparable
      treeSet0.tailSet(locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1557()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[0];
      String string0 = StringUtils.join(objectArray0, ";nAnE)");
      String string1 = StringUtils.removeStart(";nAnE)", "");
      CharSequence[] charSequenceArray0 = new CharSequence[5];
      charSequenceArray0[0] = (CharSequence) "|h0vA}]N-d";
      charSequenceArray0[1] = (CharSequence) ";nAnE)";
      charSequenceArray0[2] = (CharSequence) "|h0vA}

public void test495()  throws Throwable  {
    try {
      String string0 = "";
      String string1 = StringUtils.substringBetween((String) null, "", "8qqKbaxP'8N");
      String string2 = StringUtils.replaceChars("8qqKbaxP'8N", '!', '!');
      Object[] objectArray0 = new Object[6];
      objectArray0[0] = (Object) "";
      objectArray0[1] = (Object) null;
      objectArray0[2] = (Object) null;
      objectArray0[3] = (Object) null;
      objectArray0[4] = (Object) null;
      objectArray0[5] = (Object) null;
      String string3 = StringUtils.join(objectArray0, "");
      boolean boolean0 = StringUtils.isNumeric((CharSequence) null);
      String string4 = StringUtils.reverseDelimited("", '!');
      String[] stringArray0 = StringUtils.substringsBetween("", "", "8qqKbaxP'8N");
      String string5 = StringUtils.join((Iterator<?>) null, '\\');
      String string6 = "i\\|8nlR";
      String string7 = StringUtils.join((Object[]) null, '!', 1185, (-215));
      ArrayList<Object> arrayList0 = new ArrayList<Object>();
      ListIterator<Object> listIterator0 = arrayList0.listIterator();
      char char0 = '}';
      // Undeclared exception: java.lang.IllegalArgumentException
      // fromIndex(12) > toIndex(-29)
      arrayList0.subList(12, (-29));
    }

public void test38_dup2()  throws Throwable  {
    try {
      String string0 = null;
      String string1 = "";
      String string2 = StringUtils.substringBetween((String) null, "", "8qqKbaxP'8N");
      String string3 = StringUtils.replaceChars("8qqKbaxP'8N", '!', '!');
      String string4 = StringUtils.join((Iterator<?>) null, '!');
      Object[] objectArray0 = new Object[6];
      objectArray0[0] = (Object) "";
      objectArray0[1] = (Object) null;
      objectArray0[2] = (Object) null;
      objectArray0[3] = (Object) null;
      objectArray0[4] = (Object) null;
      objectArray0[5] = (Object) null;
      String string5 = StringUtils.join(objectArray0, "");
      boolean boolean0 = StringUtils.isNumeric((CharSequence) null);
      String string6 = StringUtils.reverseDelimited("", '!');
      String[] stringArray0 = StringUtils.substringsBetween("", "", "8qqKbaxP'8N");
      String string7 = StringUtils.join((Iterator<?>) null, '\\');
      String[] stringArray1 = StringUtils.splitByWholeSeparatorPreserveAllTokens("i|8nlR", (String) null);
      String string8 = StringUtils.chop((String) null);
      Locale locale0 = Locale.FRENCH;
      String[] stringArray2 = Locale.getISOLanguages();
      Vector<Locale.LanguageRange> vector0 = new Vector<Locale.LanguageRange>();
      TreeSet<Locale> treeSet0 = new TreeSet<Locale>();
      // Undeclared exception: java.lang.ClassCastException
      // no message in exception (getMessage() returned null)
      treeSet0.add(locale0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16()  throws Throwable  {
    try {
      String[] stringArray0 = new String[2];
      stringArray0[0] = "The String must not be empty";
      String string0 = "Qy45DRNNRU*i";
      stringArray0[1] = "Qy45DRNNRU*i";
      String[] stringArray1 = StringUtils.stripAll(stringArray0, "The String must not be empty");
      boolean boolean0 = StringUtils.startsWithAny("Qy45DRNNRU*i", stringArray1);
      String[] stringArray2 = StringUtils.splitByCharacterTypeCamelCase("");
      String string1 = StringUtils.trimToEmpty("The String must not be empty");
      String string2 = StringUtils.chop("");
      int int0 = StringUtils.countMatches("The String must not be empty", "The String must not be empty");
      String string3 = "#+bV";
      String string4 = StringUtils.join((Object[]) stringArray1, "#+bV", 1, 1);
      String string5 = StringUtils.substringBetween("#+bV", "The String must not be empty", "The String must not be empty");
      String string6 = StringUtils.rightPad("", 1, "InvocationTargetException occurred");
      String[] stringArray3 = StringUtils.splitByWholeSeparator("Array and element cannot both be null", "VX|2");
      boolean boolean1 = StringUtils.startsWithIgnoreCase("#+bV", "Qy45DRNNRU*i");
      boolean boolean2 = StringUtils.isAllLowerCase("Array and element cannot both be null");
      TreeSet<Object> treeSet0 = new TreeSet<Object>();
      String string7 = StringUtils.join((Iterable<?>) treeSet0, "I");
      String string8 = null;
      Object object0 = new Object();
      Object object1 = new Object();
      // Undeclared exception: java.lang.ClassCastException
      // java.lang.Object cannot be cast to java.lang.Comparable
      treeSet0.subSet(object0, false, object1, false);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1981()  throws Throwable  {
    try {
      TreeSet<Locale.Category> treeSet0 = new TreeSet<Locale.Category>();
      Locale.Category locale_Category0 = Locale.Category.DISPLAY;
      SortedSet<Locale.Category> sortedSet0 = treeSet0.tailSet(locale_Category0);
      String string0 = StringUtils.join((Iterable<?>) sortedSet0, "Cannot store ");
      Object object0 = new Object();
      Object[] objectArray0 = new Object[2];
      objectArray0[0] = (Object) "";
      objectArray0[1] = (Object) treeSet0;
      String string1 = StringUtils.join(objectArray0);
      boolean boolean0 = StringUtils.isAsciiPrintable("Cannot store ");
      String string2 = null;
      String string3 = "NFD";
      String string4 = StringUtils.replace((String) null, "[]", "/WShvTx1&u", 1216);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Minimum abbreviation width is 4
      StringUtils.abbreviate("Exception cloning Cloneable type ", 3461, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2259()  throws Throwable  {
    try {
      String string0 = StringUtils.trim("VDvpCt'kl#");
      int int0 = StringUtils.indexOfAnyBut((CharSequence) "VDvpCt'kl#", (CharSequence) "VDvpCt'kl#");
      String[] stringArray0 = StringUtils.splitByCharacterType("VDvpCt'kl#");
      String string1 = StringUtils.join((Object[]) stringArray0);
      CharSequence charSequence0 = null;
      boolean boolean0 = StringUtils.containsIgnoreCase("VDvpCt'kl#", (CharSequence) null);
      String string2 = StringUtils.substringBetween("n-&", "n-&");
      String string3 = StringUtils.deleteWhitespace("VDvpCt'kl#");
      String string4 = StringUtils.join((Object[]) stringArray0, "VDvpCt'kl#", 2, 2);
      char char0 = 'Z';
      String string5 = StringUtils.reverseDelimited("", 'Z');
      String string6 = StringUtils.stripToEmpty("");
      // Undeclared exception: java.lang.IllegalArgumentException
      // no message in exception (getMessage() returned null)
      CharBuffer.allocate((-1134));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20_dup1()  throws Throwable  {
    try {
      String string0 = StringUtils.strip("", "");
      boolean boolean0 = StringUtils.startsWith("", "");
      boolean boolean1 = StringUtils.endsWithIgnoreCase("", "");
      String[] stringArray0 = StringUtils.splitByCharacterTypeCamelCase("");
      int int0 = StringUtils.lastIndexOf((CharSequence) "", (-419), (-1290));
      String string1 = StringUtils.removeStart("Minimum abbreviation width is 4", "");
      boolean boolean2 = StringUtils.isAlpha("");
      String string2 = StringUtils.stripAccents("Cannot store ");
      String string3 = StringUtils.substringBetween("nSvtq$u)*P.GD]-lv4Q", "Minimum abbreviation width is 4");
      boolean boolean3 = StringUtils.equalsIgnoreCase("nSvtq$u)*P.GD]-lv4Q", "");
      String string4 = StringUtils.chop("");
      String string5 = StringUtils.chomp("nSvtq$u)*P.GD]-lv4Q");
      String string6 = StringUtils.join((Object[]) stringArray0, 'V');
      int int1 = StringUtils.indexOfAny((CharSequence) "", "org.apache.commons.lang3.StringUtils");
      String string7 = StringUtils.substring("", 122);
      String[] stringArray1 = StringUtils.splitPreserveAllTokens("InvocationTargetException occurred", "");
      String string8 = StringUtils.center("", (-3264));
      String string9 = StringUtils.swapCase("Cannot store ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Minimum abbreviation width is 4
      StringUtils.abbreviate("", (-1290));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1248()  throws Throwable  {
    try {
      String string0 = "Minimum abbreviation width is 4";
      Object[] objectArray0 = new Object[3];
      objectArray0[0] = (Object) null;
      objectArray0[1] = (Object) null;
      objectArray0[2] = (Object) null;
      String string1 = StringUtils.join(objectArray0, "_=MK");
      char char0 = 'J';
      String string2 = StringUtils.reverseDelimited((String) null, 'J');
      CharBuffer[] charBufferArray0 = new CharBuffer[1];
      CharBuffer charBuffer0 = CharBuffer.wrap((CharSequence) "_=MK");
      charBufferArray0[0] = charBuffer0;
      String string3 = StringUtils.join(charBufferArray0);
      boolean boolean0 = StringUtils.isEmpty((CharSequence) null);
      String string4 = StringUtils.upperCase("_=MK");
      // Undeclared exception: java.nio.ReadOnlyBufferException
      // no message in exception (getMessage() returned null)
      charBuffer0.put("_=MK");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2430()  throws Throwable  {
    try {
      String[] stringArray0 = StringUtils.splitByCharacterType("Minimum abbreviation width is 4");
      String string0 = StringUtils.join((Object[]) stringArray0, (String) null);
      String string1 = StringUtils.reverseDelimited("Minimum abbreviation width is 4", 'J');
      CharBuffer[] charBufferArray0 = new CharBuffer[0];
      String string2 = StringUtils.join(charBufferArray0);
      Object object0 = new Object();
      Object object1 = new Object();
      Object object2 = new Object();
      Object[] objectArray0 = new Object[8];
      objectArray0[0] = (Object) null;
      objectArray0[1] = object0;
      objectArray0[2] = (Object) null;
      objectArray0[3] = (Object) "Minimum abbreviation width is 4";
      objectArray0[4] = (Object) null;
      objectArray0[5] = (Object) null;
      objectArray0[6] = object0;
      objectArray0[7] = (Object) "Minimum abbreviation width is 4";
      String string3 = StringUtils.join(objectArray0, "Exception cloning Cloneable type ");
      int int0 = StringUtils.indexOfIgnoreCase((CharSequence) "Minimum abbreviation width is 4", (CharSequence) "Exception cloning Cloneable type ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Threshold must not be negative
      StringUtils.getLevenshteinDistance((CharSequence) "Exception cloning Cloneable type ", (CharSequence) "", (-2519));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1983()  throws Throwable  {
    try {
      String[] stringArray0 = StringUtils.splitByCharacterType("Minimum abbreviation width is 4");
      String string0 = StringUtils.join((Object[]) stringArray0, (String) null);
      String string1 = StringUtils.reverseDelimited("Minimum abbreviation width is 4", 'J');
      CharBuffer[] charBufferArray0 = new CharBuffer[0];
      String string2 = StringUtils.join(charBufferArray0);
      Object object0 = new Object();
      Object object1 = new Object();
      Object object2 = new Object();
      Object[] objectArray0 = new Object[8];
      objectArray0[0] = (Object) null;
      objectArray0[1] = object0;
      objectArray0[2] = (Object) null;
      objectArray0[3] = (Object) "Minimum abbreviation width is 4";
      objectArray0[4] = (Object) null;
      objectArray0[5] = (Object) null;
      String string3 = StringUtils.leftPad((String) null, 2, 'J');
      int int0 = StringUtils.lastIndexOf((CharSequence) "Minimum abbreviation width is 4", (CharSequence) null, 4);
      String string4 = StringUtils.join(objectArray0, 'J', 4, (-1));
      String string5 = StringUtils.rightPad((String) null, 8190, 'J');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Strings must not be null
      StringUtils.getLevenshteinDistance((CharSequence) "Minimum abbreviation width is 4", (CharSequence) null, 4187);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2029()  throws Throwable  {
    try {
      String[] stringArray0 = StringUtils.splitByCharacterType("Minimum abbreviation width is 4");
      String string0 = StringUtils.join((Object[]) stringArray0, (String) null);
      CharBuffer[] charBufferArray0 = new CharBuffer[0];
      String string1 = StringUtils.join(charBufferArray0);
      String string2 = "\\u";
      String string3 = StringUtils.upperCase(string2);
      String string4 = StringUtils.replaceChars("p{InCombiningDiacriticalMarks}+", "U", string2);
      String string5 = null;
      String string6 = StringUtils.removeEnd("Minimum abbreviation width is 4", (String) null);
      String string7 = StringUtils.join((Object[]) stringArray0, '9');
      int int0 = StringUtils.indexOfIgnoreCase((CharSequence) "Minimum abbreviation width is 4", (CharSequence) "M9inimum9 9abbreviation9 9width9 9is9 94");
      String string8 = StringUtils.removeStartIgnoreCase("i}c", "U");
      String string9 = StringUtils.lowerCase(",dAd}

}