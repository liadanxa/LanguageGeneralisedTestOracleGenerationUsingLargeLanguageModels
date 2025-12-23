// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.io.Reader;
import java.io.Writer;
import java.lang.System;
import java.nio.CharBuffer;
import java.util.Collection;
import java.util.Iterator;
import java.util.LinkedList;
import java.util.stream.IntStream;
import org.apache.commons.lang.text.StrBuilder;
import org.apache.commons.lang.text.StrMatcher;
import org.apache.commons.lang.text.StrTokenizer;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class PassingTests {

public void test12542()  throws Throwable  {
    try {
      int int0 = (-1514);
      StrBuilder strBuilder0 = new StrBuilder((-1514));
      StrBuilder strBuilder1 = new StrBuilder("");
      int int1 = 27;
      int int2 = 2662;
      StrBuilder strBuilder2 = new StrBuilder(2662);
      char char0 = 'O';
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object0 = new Object();
      int int3 = 101;
      StrBuilder strBuilder3 = new StrBuilder(27);
      StrBuilder strBuilder4 = strBuilder3.appendFixedWidthPadRight(object0, 27, 'O');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder4.delete(2063, 1640);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12299()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-D[");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u000B', (int) '\u000B', '\u000B');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[");
      StrBuilder strBuilder5 = strBuilder4.replaceFirst("IO*suWeWX-n,A.rG6d", "end < start");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      char[] charArray0 = new char[4];
      charArray0[0] = '\\';
      char char0 = 'g';
      charArray0[1] = 'g';
      charArray0[2] = '6';
      charArray0[3] = '\\';
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder6 = new StrBuilder(27);
      StrBuilder strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-');
      Object object0 = new Object();
      StrBuilder strBuilder8 = new StrBuilder(27);
      StrBuilder strBuilder9 = strBuilder6.deleteFirst("StrTokenizer");
      StrBuilder strBuilder10 = new StrBuilder(27);
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder10.new StrBuilderReader();
      strBuilder_StrBuilderReader0.reset();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -3054
      strBuilder3.toCharArray((-3054), 27);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10849()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      String string0 = "StrTokenizer";
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "");
      StrBuilder strBuilder5 = strBuilder1.setNullText("");
      StringBuffer stringBuffer0 = new StringBuffer();
      StrBuilder strBuilder6 = strBuilder5.append(stringBuffer0);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      char char0 = 'g';
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      StrBuilder strBuilder7 = new StrBuilder("-m3W`2~fKDno.o");
      int int0 = 381;
      StrBuilder strBuilder8 = strBuilder5.appendFixedWidthPadRight(381, 1341, 'g');
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      int int1 = strBuilder2.lastIndexOf(strMatcher0, 381);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder7.appendFixedWidthPadRight_original(strBuilder1, 27, '\u001D');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9747()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      String string0 = "StrTokenizer";
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "");
      StrBuilder strBuilder5 = strBuilder1.setNullText("");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      char char0 = 'g';
      char[] charArray0 = new char[0];
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      StrBuilder strBuilder6 = new StrBuilder(27);
      int int0 = 381;
      StrBuilder strBuilder7 = strBuilder5.appendFixedWidthPadRight(381, 1341, 'g');
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      int int1 = strBuilder2.lastIndexOf(strMatcher0, 381);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder6.appendFixedWidthPadRight_original(strBuilder1, 27, '\u001D');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2938()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "");
      StrBuilder strBuilder5 = strBuilder1.setNullText("");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      char[] charArray0 = new char[4];
      charArray0[0] = '\\';
      charArray0[1] = 'g';
      char char0 = '6';
      charArray0[2] = '6';
      charArray0[3] = '\\';
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder6 = new StrBuilder(27);
      StrBuilder strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-');
      boolean boolean0 = strBuilder3.contains("user.timezone");
      Object object0 = new Object();
      StrBuilder strBuilder8 = new StrBuilder(27);
      StrBuilder strBuilder9 = strBuilder6.deleteFirst("StrTokenizer");
      // Undeclared exception: java.util.NoSuchElementException
      // no message in exception (getMessage() returned null)
      strTokenizer0.next();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test764()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vm.version");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StrBuilder strBuilder1 = strBuilder0.append(1752L);
      StrBuilder strBuilder2 = strBuilder0.trim();
      StrBuilder strBuilder3 = strBuilder2.append('~');
      int int0 = 12;
      String string0 = strBuilder1.leftString(12);
      String string1 = strBuilder1.toString();
      StrBuilder strBuilder4 = strBuilder0.deleteFirst("java.vm.version");
      String string2 = strBuilder1.toString();
      boolean boolean0 = strBuilder4.contains("");
      Object object0 = new Object();
      StrBuilder strBuilder5 = strBuilder1.appendFixedWidthPadRight(object0, 12, 'F');
      StrBuilder strBuilder6 = strBuilder4.setNullText("TD");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder5.new StrBuilderWriter();
      char[] charArray0 = new char[2];
      charArray0[0] = 'F';
      charArray0[1] = '0';
      strBuilder_StrBuilderWriter0.write(charArray0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // Invalid length: 1440
      strBuilder_StrBuilderWriter0.write(charArray0, 1, 1440);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test416()  throws Throwable  {
    try {
      int int0 = 10;
      StrBuilder strBuilder0 = new StrBuilder(10);
      StrBuilder strBuilder1 = strBuilder0.appendNull();
      StrBuilder strBuilder2 = strBuilder0.append((long) 10);
      StrBuilder strBuilder3 = strBuilder1.trim();
      StrBuilder strBuilder4 = strBuilder1.append('~');
      String string0 = strBuilder0.toString();
      StrBuilder strBuilder5 = strBuilder0.deleteFirst("org.apache.commons.lang.text.StrMatcher");
      String string1 = strBuilder5.toString();
      boolean boolean0 = strBuilder5.contains("org.apache.commons.lang.text.StrMatcher");
      Object object0 = new Object();
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(object0, 1479, 'F');
      String string2 = "org.apache.commons.lang.text.StrBuilder$StrBuilderReader";
      StrBuilder strBuilder7 = strBuilder0.setNullText("org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder6.new StrBuilderWriter();
      char[] charArray0 = new char[9];
      charArray0[0] = '~';
      charArray0[1] = '0';
      charArray0[2] = 'F';
      charArray0[3] = 'F';
      strBuilder_StrBuilderWriter0.write(charArray0);
      charArray0[4] = '~';
      charArray0[5] = '~';
      charArray0[6] = '~';
      charArray0[7] = 'F';
      charArray0[8] = 'F';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // Invalid startIndex: 1479
      strBuilder_StrBuilderWriter0.write(charArray0, 1479, 1479);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test76()  throws Throwable  {
    try {
      String string0 = "pOh_8";
      StrBuilder strBuilder0 = new StrBuilder("pOh_8");
      StrBuilder strBuilder1 = strBuilder0.setNullText("pOh_8");
      StrBuilder strBuilder2 = strBuilder1.append(0L);
      int int0 = (-1391);
      char char0 = 'Z';
      StrBuilder strBuilder3 = strBuilder1.appendFixedWidthPadRight((-1391), (-1391), 'Z');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1391
      strBuilder3.insert((-1391), '|');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16348()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((-2958), (-2958), '^');
      int int0 = 23;
      StrBuilder strBuilder2 = strBuilder0.appendFixedWidthPadRight((-729), 23, '^');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      // Undeclared exception: java.lang.UnsupportedOperationException
      // remove() is unsupported
      strBuilder_StrBuilderTokenizer0.remove();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16414()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-1514));
      StrBuilder strBuilder1 = new StrBuilder("");
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.cloneReset();
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder3.appendFixedWidthPadRight_original(object0, 5, '4');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16372()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-1514));
      StrBuilder strBuilder1 = new StrBuilder("");
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrBuilder strBuilder4 = strBuilder1.appendFixedWidthPadLeft((-50), (-3151), '3');
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      StrBuilder strBuilder5 = new StrBuilder(48);
      StrBuilder strBuilder6 = new StrBuilder(2424);
      int int0 = 15;
      char char0 = '!';
      StrBuilder strBuilder7 = strBuilder2.appendFixedWidthPadRight(15, 15, '!');
      Object object1 = strBuilder_StrBuilderTokenizer0.clone();
      int int1 = 277;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder7.toCharArray(277, 2424);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9650()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-1514));
      StrBuilder strBuilder1 = new StrBuilder("");
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      StrBuilder strBuilder4 = new StrBuilder(48);
      StrBuilder strBuilder5 = new StrBuilder(2424);
      int int0 = 15;
      StrBuilder strBuilder6 = strBuilder2.appendFixedWidthPadRight(15, 15, '!');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = (StrBuilder.StrBuilderTokenizer)strBuilder_StrBuilderTokenizer0.clone();
      StrBuilder strBuilder7 = strBuilder6.appendFixedWidthPadRight(15, 277, '!');
      boolean boolean1 = strBuilder_StrBuilderTokenizer1.isEmptyTokenAsNull();
      Object object1 = new Object();
      Object object2 = new Object();
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder6.appendFixedWidthPadRight_original(strBuilder1, 15, '!');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test262()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vm.version");
      StrBuilder strBuilder1 = strBuilder0.replaceAll("StrTokenizer", "aBgKG[");
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder1.replaceAll("", "aBgKG[");
      StrBuilder strBuilder4 = strBuilder0.setNullText("aBgKG[");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrMatcher strMatcher1 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher1);
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      StrBuilder strBuilder5 = new StrBuilder(46);
      StrBuilder strBuilder6 = strBuilder3.appendFixedWidthPadRight(4, 4, '\"');
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      int int0 = strBuilder2.lastIndexOf((StrMatcher) strMatcher_NoMatcher0, 46);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder4.appendFixedWidthPadRight_original(strMatcher0, 46, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test153()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder0.replaceAll("", "");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = (StrBuilder.StrBuilderTokenizer)strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      StrBuilder strBuilder5 = new StrBuilder(27);
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-');
      char[] charArray0 = new char[8];
      charArray0[0] = '1';
      charArray0[1] = '%';
      charArray0[2] = 'G';
      charArray0[3] = '.';
      charArray0[4] = 'x';
      charArray0[5] = 'C';
      charArray0[6] = 'S';
      charArray0[7] = '\"';
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder_StrBuilderTokenizer1.tokenize(charArray0, 9, 116);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test39()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "");
      StrBuilder strBuilder5 = strBuilder1.setNullText("");
      StringBuffer stringBuffer0 = new StringBuffer();
      StrBuilder strBuilder6 = strBuilder5.append(stringBuffer0);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      StrBuilder strBuilder7 = new StrBuilder("-m3W`2~fKDno.o");
      StrBuilder strBuilder8 = strBuilder5.appendFixedWidthPadRight(381, 1341, 'g');
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      int int0 = strBuilder2.lastIndexOf(strMatcher0, 381);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder7.appendFixedWidthPadRight_original(strBuilder1, 27, '\u001D');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test778()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vm.version");
      StrBuilder strBuilder1 = new StrBuilder();
      String string0 = strBuilder1.leftString((-924));
      StrBuilder strBuilder2 = strBuilder0.replaceAll("", "java.vm.version");
      String string1 = strBuilder0.leftString((-2175));
      StrBuilder strBuilder3 = strBuilder2.setNullText("java.vm.version");
      StrBuilder strBuilder4 = new StrBuilder((-5438));
      StrBuilder strBuilder5 = strBuilder0.appendFixedWidthPadRight((Object) strBuilder4, (-5438), '@');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      char[] charArray0 = new char[4];
      charArray0[0] = 'w';
      charArray0[1] = 'M';
      charArray0[2] = 'T';
      charArray0[3] = 'a';
      StrBuilder strBuilder6 = strBuilder0.append(charArray0);
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      Object object1 = new Object();
      StrBuilder strBuilder7 = new StrBuilder(4466);
      StrBuilder strBuilder8 = new StrBuilder("");
      StrBuilder strBuilder9 = strBuilder8.appendFixedWidthPadRight(object0, 0, '[');
      int int0 = strBuilder1.length();
      Object object2 = new Object();
      StrBuilder strBuilder10 = strBuilder0.appendFixedWidthPadRight((Object) strBuilder2, 0, '<');
      StringBuffer stringBuffer0 = null;
      stringBuffer0 = new StringBuffer((-452));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test169()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("DC07;GZyBoPV_5=0s");
      int int0 = (-631);
      StrBuilder strBuilder1 = new StrBuilder((-631));
      char char0 = 'x';
      StrBuilder strBuilder2 = strBuilder1.appendFixedWidthPadRight((Object) strBuilder0, (-44), 'x');
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder2.appendFixedWidthPadRight_original(strBuilder3, (-631), 'x');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder4.append(strBuilder0, (-631), (-1823));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2083()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-1514));
      StrBuilder strBuilder1 = new StrBuilder("");
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getDelimiterMatcher();
      int int0 = strBuilder3.indexOf(strMatcher0);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder1.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer1.clone();
      boolean boolean0 = strBuilder_StrBuilderTokenizer1.isEmptyTokenAsNull();
      Object object1 = new Object();
      char[] charArray0 = new char[1];
      charArray0[0] = 'z';
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder4 = new StrBuilder((-1832));
      StrBuilder strBuilder5 = strBuilder4.appendFixedWidthPadRight(2082, 473, 'x');
      Object object2 = new Object();
      StrBuilder strBuilder6 = new StrBuilder((-1766));
      StrBuilder strBuilder7 = new StrBuilder();
      StrBuilder strBuilder8 = new StrBuilder(3);
      StrBuilder strBuilder9 = strBuilder0.appendFixedWidthPadRight((Object) strBuilder8, (-1832), '?');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1766
      strBuilder3.validateRange((-1766), 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1959()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "");
      StrBuilder strBuilder5 = strBuilder1.setNullText("");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      StrBuilder strBuilder6 = new StrBuilder(27);
      char char0 = 'w';
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder1.appendFixedWidthPadRight_original(strBuilder5, 16, 'w');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1871()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "");
      StrBuilder strBuilder5 = strBuilder1.setNullText("");
      StringBuffer stringBuffer0 = new StringBuffer();
      StrBuilder strBuilder6 = strBuilder5.append(stringBuffer0);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      StrBuilder strBuilder7 = new StrBuilder("-m3W`2~fKDno.o");
      StrBuilder strBuilder8 = strBuilder5.appendFixedWidthPadRight(381, 1341, 'g');
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      int int0 = strBuilder2.lastIndexOf(strMatcher0, 381);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder7.appendFixedWidthPadRight_original(strBuilder1, 27, '\u001D');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2404()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vendor.url");
      StrBuilder strBuilder1 = new StrBuilder();
      strBuilder1.size = (int) 'I';
      StrBuilder strBuilder2 = new StrBuilder("");
      strBuilder2.size = (-1176);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      Object object1 = new Object();
      StrBuilder strBuilder3 = new StrBuilder(528);
      StrBuilder strBuilder4 = strBuilder3.appendFixedWidthPadRight(object0, 15, 'I');
      StrBuilder strBuilder5 = strBuilder2.clear();
      StrBuilder strBuilder6 = strBuilder4.reverse();
      StrBuilder strBuilder7 = strBuilder0.appendNull();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      char[] charArray0 = new char[2];
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // Invalid startIndex: 8
      strBuilder2.append(charArray0, 2146, 8);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2028()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(5);
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((-3273), 33, '-');
      Object object0 = new Object();
      Object object1 = new Object();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object2 = strBuilder_StrBuilderTokenizer0.cloneReset();
      int int0 = 32;
      char[] charArray0 = new char[2];
      charArray0[0] = '3';
      charArray0[1] = 'y';
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      char char0 = '`';
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder0.appendFixedWidthPadRight_original(object2, 32, '`');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1106()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(5);
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((-3273), 33, '-');
      Object object0 = new Object();
      Object object1 = new Object();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object2 = strBuilder_StrBuilderTokenizer0.cloneReset();
      int int0 = 32;
      char char0 = '`';
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder0.appendFixedWidthPadRight_original(object2, 32, '`');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test57()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(10);
      StrBuilder strBuilder1 = strBuilder0.appendNull();
      StrBuilder strBuilder2 = strBuilder0.append((long) 10);
      StrBuilder strBuilder3 = strBuilder1.trim();
      StrBuilder strBuilder4 = strBuilder1.append('~');
      String string0 = strBuilder0.toString();
      StrBuilder strBuilder5 = strBuilder0.deleteFirst("org.apache.commons.lang.text.StrMatcher");
      String string1 = strBuilder5.toString();
      boolean boolean0 = strBuilder5.contains("org.apache.commons.lang.text.StrMatcher");
      Object object0 = new Object();
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(object0, 1479, 'F');
      StrBuilder strBuilder7 = strBuilder0.setNullText("org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder6.new StrBuilderWriter();
      char[] charArray0 = new char[9];
      charArray0[0] = '~';
      charArray0[1] = '0';
      charArray0[2] = 'F';
      charArray0[3] = 'F';
      strBuilder_StrBuilderWriter0.write(charArray0);
      charArray0[4] = '~';
      charArray0[5] = '~';
      charArray0[6] = '~';
      charArray0[7] = 'F';
      charArray0[8] = 'F';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // Invalid startIndex: 1479
      strBuilder_StrBuilderWriter0.write(charArray0, 1479, 1479);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2945()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vendor.url");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('I');
      strBuilder1.size = (int) 'I';
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrBuilder strBuilder4 = strBuilder2.replaceAll("5.0", "");
      StrBuilder strBuilder5 = strBuilder3.setNullText("");
      StrBuilder strBuilder6 = new StrBuilder(73);
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      StrBuilder strBuilder7 = strBuilder3.appendFixedWidthPadRight(object0, 73, 'Y');
      StrBuilder strBuilder8 = new StrBuilder();
      StrBuilder strBuilder9 = strBuilder8.appendFixedWidthPadRight_original("", 24, 'Y');
      int int0 = (-4061);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder5.append(strBuilder0, (-4061), (-4061));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test980()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-1514));
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = strBuilder0.appendFixedWidthPadRight(48, 27, '-');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object1 = new Object();
      StrBuilder strBuilder3 = new StrBuilder((-635));
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      StrBuilder strBuilder4 = new StrBuilder("end < start");
      StrBuilder strBuilder5 = strBuilder2.appendFixedWidthPadRight(381, 48, '0');
      Object object2 = strBuilder_StrBuilderTokenizer0.clone();
      StrBuilder strBuilder6 = new StrBuilder("end < start");
      int int0 = strBuilder1.lastIndexOf((StrMatcher) strMatcher_NoMatcher0, 2);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder5.appendFixedWidthPadRight_original(strBuilder2, 48, '0');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test946()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      Object object0 = new Object();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(object0, 108, 'Y');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 108
      strBuilder0.charAt(108);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test57_dup1()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(10);
      StrBuilder strBuilder1 = strBuilder0.appendNull();
      StrBuilder strBuilder2 = strBuilder0.append((long) 10);
      StrBuilder strBuilder3 = strBuilder1.trim();
      StrBuilder strBuilder4 = strBuilder1.append('~');
      String string0 = strBuilder0.toString();
      StrBuilder strBuilder5 = strBuilder0.deleteFirst("org.apache.commons.lang.text.StrMatcher");
      String string1 = strBuilder5.toString();
      boolean boolean0 = strBuilder5.contains("org.apache.commons.lang.text.StrMatcher");
      Object object0 = new Object();
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(object0, 1479, 'F');
      StrBuilder strBuilder7 = strBuilder0.setNullText("org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder6.new StrBuilderWriter();
      char[] charArray0 = new char[9];
      charArray0[0] = '~';
      charArray0[1] = '0';
      charArray0[2] = 'F';
      charArray0[3] = 'F';
      strBuilder_StrBuilderWriter0.write(charArray0);
      charArray0[4] = '~';
      charArray0[5] = '~';
      charArray0[6] = '~';
      charArray0[7] = 'F';
      charArray0[8] = 'F';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // Invalid startIndex: 1479
      strBuilder_StrBuilderWriter0.write(charArray0, 1479, 1479);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test39_dup1()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "");
      StrBuilder strBuilder5 = strBuilder1.setNullText("");
      StringBuffer stringBuffer0 = new StringBuffer();
      StrBuilder strBuilder6 = strBuilder5.append(stringBuffer0);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      StrBuilder strBuilder7 = new StrBuilder("-m3W`2~fKDno.o");
      StrBuilder strBuilder8 = strBuilder5.appendFixedWidthPadRight(381, 1341, 'g');
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      int int0 = strBuilder2.lastIndexOf(strMatcher0, 381);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder7.appendFixedWidthPadRight_original(strBuilder1, 27, '\u001D');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2319()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-1514));
      StrBuilder strBuilder1 = new StrBuilder("");
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      String string0 = "=_@Qzpe4\"R18\"+B2";
      StrBuilder strBuilder4 = new StrBuilder("=_@Qzpe4\"R18\"+B2");
      int int0 = 3413;
      StrBuilder strBuilder5 = new StrBuilder(3413);
      StrBuilder strBuilder6 = new StrBuilder(3413);
      StrBuilder strBuilder7 = strBuilder6.appendFixedWidthPadRight((Object) strBuilder5, 5, ';');
      // Undeclared exception: java.util.NoSuchElementException
      // no message in exception (getMessage() returned null)
      strBuilder_StrBuilderTokenizer0.previous();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1022()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-D[");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u000B', (int) '\u000B', '\u000B');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrBuilder strBuilder5 = strBuilder0.replaceAll("Ho`40(i2a#y^omdE?ef", "length must be valid");
      StrBuilder strBuilder6 = strBuilder2.setNullText("Ho`40(i2a#y^omdE?ef");
      StrBuilder strBuilder7 = new StrBuilder("");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder4.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer1.cloneReset();
      int int0 = 32;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder6.appendFixedWidthPadRight_original(object0, 32, 'F');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2014()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "");
      StrBuilder strBuilder4 = strBuilder1.setNullText("");
      StringBuffer stringBuffer0 = new StringBuffer();
      StrBuilder strBuilder5 = strBuilder4.append(stringBuffer0);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      StrBuilder strBuilder6 = new StrBuilder("-m3W`2~fKDno.o");
      StrBuilder strBuilder7 = strBuilder4.appendFixedWidthPadRight(381, 1341, 'g');
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      int int0 = strBuilder0.lastIndexOf(strMatcher0, 381);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder6.appendFixedWidthPadRight_original(strBuilder1, 27, '\u001D');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1704()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-1514));
      StrBuilder strBuilder1 = new StrBuilder("");
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrBuilder strBuilder4 = new StrBuilder("=_@Qzpe4\"R18\"+B2");
      int int0 = 3413;
      StrBuilder strBuilder5 = new StrBuilder(3413);
      StrBuilder strBuilder6 = new StrBuilder(3413);
      StrBuilder strBuilder7 = strBuilder6.appendFixedWidthPadRight((Object) strBuilder5, 5, ';');
      // Undeclared exception: java.util.NoSuchElementException
      // no message in exception (getMessage() returned null)
      strBuilder_StrBuilderTokenizer0.previous();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2113()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("~");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder0.replaceAll("~", "~");
      StrBuilder strBuilder4 = strBuilder1.setNullText("~");
      StrTokenizer strTokenizer0 = strBuilder4.asTokenizer();
      StrBuilder strBuilder5 = strBuilder0.setNullText("Invalid offset: ");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder5.new StrBuilderTokenizer();
      int int0 = 2296;
      char char0 = '$';
      StrBuilder strBuilder6 = strBuilder0.appendFixedWidthPadRight(2296, 2296, '$');
      StrBuilder strBuilder7 = new StrBuilder(2296);
      StrBuilder strBuilder8 = new StrBuilder();
      // Undeclared exception: java.util.NoSuchElementException
      // no message in exception (getMessage() returned null)
      strBuilder_StrBuilderTokenizer0.previous();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2180()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-1514));
      StrBuilder strBuilder1 = new StrBuilder("");
      StrBuilder strBuilder2 = new StrBuilder("");
      int int0 = (-1153);
      char char0 = 'U';
      StrBuilder strBuilder3 = strBuilder2.appendFixedWidthPadRight((-1153), 1468, 'U');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrBuilder strBuilder4 = new StrBuilder("os.version");
      int int1 = 3413;
      StrBuilder strBuilder5 = new StrBuilder(1468);
      StrBuilder strBuilder6 = new StrBuilder(1484);
      StrBuilder strBuilder7 = strBuilder3.appendFixedWidthPadRight((Object) strBuilder5, 1468, '5');
      // Undeclared exception: java.util.NoSuchElementException
      // no message in exception (getMessage() returned null)
      strBuilder_StrBuilderTokenizer0.previous();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2428()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("~");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder0.replaceAll("~", "~");
      StrBuilder strBuilder4 = strBuilder1.setNullText("~");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      StrBuilder strBuilder5 = strBuilder1.appendFixedWidthPadRight(27, 27, '-');
      StrBuilder strBuilder6 = new StrBuilder(27);
      int int0 = 568;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder6.substring(237);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test555()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vm.version");
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = strBuilder0.replaceAll("", "java.vm.version");
      StrBuilder strBuilder3 = strBuilder2.setNullText("java.vm.version");
      StrBuilder strBuilder4 = strBuilder0.appendFixedWidthPadRight((Object) null, 10, '?');
      StrBuilder strBuilder5 = strBuilder1.setNullText("org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder5.new StrBuilderWriter();
      char[] charArray0 = new char[7];
      charArray0[0] = '?';
      charArray0[1] = '?';
      charArray0[2] = '?';
      charArray0[3] = '?';
      charArray0[4] = '?';
      charArray0[5] = '?';
      charArray0[6] = '?';
      strBuilder_StrBuilderWriter0.write(charArray0);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder0.new StrBuilderWriter();
      char[] charArray1 = new char[9];
      charArray1[0] = '?';
      charArray1[1] = '?';
      charArray1[2] = '?';
      charArray1[3] = '?';
      charArray1[4] = '?';
      charArray0[4] = '?';
      charArray1[6] = '9';
      charArray1[7] = '?';
      charArray1[8] = '?';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // Invalid startIndex: 2809
      strBuilder_StrBuilderWriter1.write(charArray1, 2809, 2809);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test154()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-D[");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u000B', (int) '\u000B', '\u000B');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      char[] charArray0 = new char[4];
      charArray0[0] = '\\';
      charArray0[1] = 'g';
      charArray0[2] = '6';
      charArray0[3] = '\\';
      StrBuilder strBuilder5 = new StrBuilder();
      StringBuffer stringBuffer0 = new StringBuffer("Solaris");
      int int0 = 1444;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder5.append(stringBuffer0, (-2574), 1444);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test57_dup2()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(10);
      StrBuilder strBuilder1 = strBuilder0.appendNull();
      StrBuilder strBuilder2 = strBuilder0.append((long) 10);
      StrBuilder strBuilder3 = strBuilder1.trim();
      StrBuilder strBuilder4 = strBuilder1.append('~');
      String string0 = strBuilder0.toString();
      StrBuilder strBuilder5 = strBuilder0.deleteFirst("org.apache.commons.lang.text.StrMatcher");
      String string1 = strBuilder5.toString();
      boolean boolean0 = strBuilder5.contains("org.apache.commons.lang.text.StrMatcher");
      Object object0 = new Object();
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(object0, 1479, 'F');
      StrBuilder strBuilder7 = strBuilder0.setNullText("org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder6.new StrBuilderWriter();
      char[] charArray0 = new char[9];
      charArray0[0] = '~';
      charArray0[1] = '0';
      charArray0[2] = 'F';
      charArray0[3] = 'F';
      strBuilder_StrBuilderWriter0.write(charArray0);
      charArray0[4] = '~';
      charArray0[5] = '~';
      charArray0[6] = '~';
      charArray0[7] = 'F';
      charArray0[8] = 'F';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // Invalid startIndex: 1479
      strBuilder_StrBuilderWriter0.write(charArray0, 1479, 1479);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test39_dup2()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "");
      StrBuilder strBuilder5 = strBuilder1.setNullText("");
      StringBuffer stringBuffer0 = new StringBuffer();
      StrBuilder strBuilder6 = strBuilder5.append(stringBuffer0);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      StrBuilder strBuilder7 = new StrBuilder("-m3W`2~fKDno.o");
      StrBuilder strBuilder8 = strBuilder5.appendFixedWidthPadRight(381, 1341, 'g');
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      int int0 = strBuilder2.lastIndexOf(strMatcher0, 381);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder7.appendFixedWidthPadRight_original(strBuilder1, 27, '\u001D');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test635()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-D[");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u000B', (int) '\u000B', '\u000B');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      char[] charArray0 = new char[7];
      charArray0[0] = '5';
      charArray0[1] = 'J';
      charArray0[2] = 'd';
      charArray0[3] = 'C';
      charArray0[4] = 'p';
      charArray0[6] = 'e';
      StrBuilder strBuilder4 = strBuilder2.append(charArray0);
      int int0 = (-768);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -768
      strBuilder3.insert((-768), (-1182.69261935018));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test631()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-D[");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u000B', (int) '\u000B', '\u000B');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      char[] charArray0 = new char[7];
      charArray0[0] = '5';
      charArray0[1] = 'J';
      charArray0[2] = 'd';
      charArray0[3] = 'C';
      charArray0[4] = 'p';
      charArray0[6] = 'e';
      StrBuilder strBuilder5 = strBuilder2.append(charArray0);
      int int0 = (-768);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -768
      strBuilder3.insert((-768), (-1182.69261935018));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test523()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(5);
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((-3273), 33, '-');
      char[] charArray0 = new char[8];
      charArray0[0] = ';';
      int int0 = 117;
      StrBuilder strBuilder2 = new StrBuilder(48);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder0.appendFixedWidthPadRight_original(strBuilder2, 15, ';');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test139()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-D[");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u000B', (int) '\u000B', '\u000B');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      char[] charArray0 = new char[7];
      charArray0[0] = '5';
      charArray0[1] = 'J';
      charArray0[2] = 'd';
      charArray0[3] = 'C';
      charArray0[4] = 'p';
      charArray0[6] = 'e';
      StrBuilder strBuilder5 = strBuilder2.append(charArray0);
      int int0 = (-768);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -768
      strBuilder3.insert((-768), (-1182.69261935018));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test57_dup3()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(10);
      StrBuilder strBuilder1 = strBuilder0.appendNull();
      StrBuilder strBuilder2 = strBuilder0.append((long) 10);
      StrBuilder strBuilder3 = strBuilder1.trim();
      StrBuilder strBuilder4 = strBuilder1.append('~');
      String string0 = strBuilder0.toString();
      StrBuilder strBuilder5 = strBuilder0.deleteFirst("org.apache.commons.lang.text.StrMatcher");
      String string1 = strBuilder5.toString();
      boolean boolean0 = strBuilder5.contains("org.apache.commons.lang.text.StrMatcher");
      Object object0 = new Object();
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(object0, 1479, 'F');
      StrBuilder strBuilder7 = strBuilder0.setNullText("org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder6.new StrBuilderWriter();
      char[] charArray0 = new char[9];
      charArray0[0] = '~';
      charArray0[1] = '0';
      charArray0[2] = 'F';
      charArray0[3] = 'F';
      strBuilder_StrBuilderWriter0.write(charArray0);
      charArray0[4] = '~';
      charArray0[5] = '~';
      charArray0[6] = '~';
      charArray0[7] = 'F';
      charArray0[8] = 'F';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // Invalid startIndex: 1479
      strBuilder_StrBuilderWriter0.write(charArray0, 1479, 1479);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test39_dup3()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "");
      StrBuilder strBuilder5 = strBuilder1.setNullText("");
      StringBuffer stringBuffer0 = new StringBuffer();
      StrBuilder strBuilder6 = strBuilder5.append(stringBuffer0);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      StrBuilder strBuilder7 = new StrBuilder("-m3W`2~fKDno.o");
      StrBuilder strBuilder8 = strBuilder5.appendFixedWidthPadRight(381, 1341, 'g');
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      int int0 = strBuilder2.lastIndexOf(strMatcher0, 381);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder7.appendFixedWidthPadRight_original(strBuilder1, 27, '\u001D');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3445()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-D[");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u000B', (int) '\u000B', '\u000B');
      StrBuilder strBuilder2 = strBuilder0.trim();
      StrBuilder strBuilder3 = strBuilder2.append('a');
      String string0 = strBuilder1.toString();
      StrBuilder strBuilder4 = strBuilder1.deleteFirst("user.region");
      String string1 = strBuilder0.toString();
      boolean boolean0 = strBuilder3.contains("user.region");
      Object object0 = new Object();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object1 = strBuilder_StrBuilderTokenizer0.cloneReset();
      StrBuilder strBuilder5 = strBuilder1.appendFixedWidthPadRight(object1, 10009, 'a');
      StrBuilder strBuilder6 = strBuilder1.setNullText("user.region");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder3.new StrBuilderWriter();
      char[] charArray0 = new char[4];
      charArray0[0] = 'a';
      charArray0[1] = 'a';
      charArray0[2] = 'a';
      charArray0[3] = 'a';
      strBuilder_StrBuilderWriter0.write(charArray0);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      strBuilder4.deleteFirst("&U@zX?^j-");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1424()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-D[");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u000B', (int) '\u000B', '\u000B');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      char[] charArray0 = new char[4];
      charArray0[0] = '\\';
      charArray0[1] = 'g';
      charArray0[2] = '6';
      charArray0[3] = '\\';
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder5 = new StrBuilder(27);
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-');
      Object object0 = new Object();
      StrBuilder strBuilder7 = new StrBuilder(27);
      StrBuilder strBuilder8 = new StrBuilder(1796);
      StrBuilder strBuilder9 = strBuilder8.appendFixedWidthPadRight((Object) strBuilder3, 1796, 'm');
      StrBuilder strBuilder10 = new StrBuilder();
      StrBuilder strBuilder11 = strBuilder10.deleteFirst((String) null);
      StrBuilder strBuilder12 = strBuilder1.appendFixedWidthPadRight((Object) strBuilder4, 1796, '_');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder11.substring(9884, 9884);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2452()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-D[");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u000B', (int) '\u000B', '\u000B');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrMatcher strMatcher0 = StrMatcher.quoteMatcher();
      int int0 = (-2224);
      int int1 = 1;
      int int2 = strBuilder0.indexOf(strMatcher0, 1);
      StrBuilder strBuilder4 = strBuilder0.replaceAll("vALT", "vALT");
      StrBuilder strBuilder5 = strBuilder4.setNullText("vALT");
      StrBuilder strBuilder6 = new StrBuilder("vALT");
      int int3 = 4;
      StrBuilder strBuilder7 = new StrBuilder(4);
      char char0 = 'u';
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder3.appendFixedWidthPadRight_original(strBuilder7, 4, 'u');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3389()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-D[");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u000B', (int) '\u000B', '\u000B');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrMatcher strMatcher0 = StrMatcher.quoteMatcher();
      int int0 = (-2224);
      int int1 = strBuilder0.indexOf(strMatcher0, 1);
      StrBuilder strBuilder4 = strBuilder0.replaceAll("vALT", "vALT");
      StrBuilder strBuilder5 = strBuilder4.setNullText("vALT");
      StrBuilder strBuilder6 = new StrBuilder("vALT");
      int int2 = 4;
      StrBuilder strBuilder7 = new StrBuilder(4);
      int int3 = 4;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder3.appendFixedWidthPadRight_original(strBuilder7, 4, 'u');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2997()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("~");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder0.replaceAll("~", "~");
      StrBuilder strBuilder4 = strBuilder1.setNullText("~");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      int int0 = 380;
      StrBuilder strBuilder5 = new StrBuilder(380);
      int int1 = 111;
      StrTokenizer strTokenizer0 = StrTokenizer.getCSVInstance("+B_.Xeo7N}6n1~err");
      char char0 = '+';
      StrBuilder strBuilder6 = strBuilder4.appendFixedWidthPadRight((Object) null, 111, '+');
      int int2 = 39;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder6.appendFixedWidthPadRight_original(strBuilder_StrBuilderTokenizer0, 39, '+');
    }

public void test460()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = strBuilder0.replaceAll("Solaris", "org.apache.commons.lang.SystemUtils");
      StrBuilder strBuilder3 = strBuilder0.setNullText("");
      StrBuilder strBuilder4 = new StrBuilder("");
      StrBuilder strBuilder5 = new StrBuilder(0);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.next();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder1.new StrBuilderTokenizer();
      Object object1 = strBuilder_StrBuilderTokenizer1.clone();
      StrBuilder strBuilder6 = strBuilder2.appendFixedWidthPadRight(object1, 0, 'j');
      Object object2 = strBuilder_StrBuilderTokenizer0.previous();
      char char0 = 'M';
      StrBuilder strBuilder7 = new StrBuilder();
      StrBuilder strBuilder8 = strBuilder7.appendFixedWidthPadRight_original("", 0, 'M');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder0.append(strBuilder5, (-1297), 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test259()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(101);
      String string0 = strBuilder0.leftString(48);
      StrBuilder strBuilder1 = strBuilder0.replaceAll("", "-F;_+_=CFoh,`V");
      StrBuilder strBuilder2 = strBuilder1.setNullText("");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = new StrBuilder((-2161));
      StrBuilder strBuilder5 = strBuilder0.appendFixedWidthPadRight((Object) strBuilder4, 48, '');
      StrBuilder strBuilder6 = new StrBuilder();
      int int0 = 8;
      StrBuilder strBuilder7 = strBuilder5.appendFixedWidthPadRight_original(strBuilder6, 8, '1');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder5.append(strBuilder7, (-1833), 8);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test221()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vm.version");
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = strBuilder0.replaceAll("", "java.vm.version");
      StrBuilder strBuilder3 = strBuilder2.setNullText("java.vm.version");
      StrBuilder strBuilder4 = new StrBuilder((-5438));
      StrBuilder strBuilder5 = strBuilder3.appendFixedWidthPadRight((Object) strBuilder4, (-5438), '@');
      StrBuilder strBuilder6 = strBuilder0.appendFixedWidthPadRight(1, 10, '/');
      StrBuilder strBuilder7 = new StrBuilder();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder7.new StrBuilderReader();
      char[] charArray0 = new char[0];
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder_StrBuilderReader0.read(charArray0, 1, 1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test57_dup4()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(10);
      StrBuilder strBuilder1 = strBuilder0.appendNull();
      StrBuilder strBuilder2 = strBuilder0.append((long) 10);
      StrBuilder strBuilder3 = strBuilder1.trim();
      StrBuilder strBuilder4 = strBuilder1.append('~');
      String string0 = strBuilder0.toString();
      StrBuilder strBuilder5 = strBuilder0.deleteFirst("org.apache.commons.lang.text.StrMatcher");
      String string1 = strBuilder5.toString();
      boolean boolean0 = strBuilder5.contains("org.apache.commons.lang.text.StrMatcher");
      Object object0 = new Object();
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(object0, 1479, 'F');
      StrBuilder strBuilder7 = strBuilder0.setNullText("org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder6.new StrBuilderWriter();
      char[] charArray0 = new char[9];
      charArray0[0] = '~';
      charArray0[1] = '0';
      charArray0[2] = 'F';
      charArray0[3] = 'F';
      strBuilder_StrBuilderWriter0.write(charArray0);
      charArray0[4] = '~';
      charArray0[5] = '~';
      charArray0[6] = '~';
      charArray0[7] = 'F';
      charArray0[8] = 'F';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // Invalid startIndex: 1479
      strBuilder_StrBuilderWriter0.write(charArray0, 1479, 1479);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test39_dup4()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "");
      StrBuilder strBuilder5 = strBuilder1.setNullText("");
      StringBuffer stringBuffer0 = new StringBuffer();
      StrBuilder strBuilder6 = strBuilder5.append(stringBuffer0);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      StrBuilder strBuilder7 = new StrBuilder("-m3W`2~fKDno.o");
      StrBuilder strBuilder8 = strBuilder5.appendFixedWidthPadRight(381, 1341, 'g');
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      int int0 = strBuilder2.lastIndexOf(strMatcher0, 381);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder7.appendFixedWidthPadRight_original(strBuilder1, 27, '\u001D');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16716()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(26, 26, 'g');
      Object object0 = new Object();
      StrBuilder strBuilder2 = new StrBuilder("Invalid offset: ");
      int int0 = 1;
      int int1 = strBuilder2.validateRange(1, 1074);
      char char0 = 'B';
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder1.appendFixedWidthPadRight_original(strBuilder2, 1, 'B');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14950()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      char char0 = 'E';
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(53, 1780, 'g');
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = strBuilder2.appendFixedWidthPadRight(53, 1780, '');
      StrBuilder strBuilder4 = new StrBuilder();
      char char1 = strBuilder3.charAt(26);
      StrBuilder strBuilder5 = new StrBuilder();
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder3.appendFixedWidthPadRight_original(strBuilder5, 26, 'E');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1125()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = 989;
      strBuilder_StrBuilderReader0.mark(989);
      int int1 = strBuilder_StrBuilderReader0.read();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(989, 3, '9');
      StrMatcher strMatcher0 = StrMatcher.noneMatcher();
      int int2 = strBuilder0.indexOf(strMatcher0, (-1));
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteChar('f');
      StrBuilder strBuilder2 = strBuilder0.deleteAll(strMatcher0);
      String string0 = "";
      boolean boolean0 = strBuilder2.endsWith("");
      StrMatcher strMatcher1 = StrMatcher.stringMatcher("");
      StrBuilder strBuilder3 = strBuilder2.setLength(3);
      StrBuilder strBuilder4 = strBuilder2.deleteFirst('~');
      StrBuilder strBuilder5 = new StrBuilder();
      StrBuilder strBuilder6 = strBuilder5.append(strBuilder4);
      char[] charArray0 = strBuilder5.toCharArray();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder3.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.close();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder5.charAt((-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test468()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.trim();
      int int0 = strBuilder0.length();
      StrBuilder strBuilder2 = strBuilder0.appendFixedWidthPadRight((Object) strBuilder1, (-2025), '}');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder1.appendFixedWidthPadRight_original(object0, 32, ';');
    }

public void test153_dup1()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.trim();
      int int0 = strBuilder0.length();
      char[] charArray0 = new char[7];
      charArray0[0] = '!';
      charArray0[1] = 'Q';
      charArray0[2] = '[';
      charArray0[3] = ';';
      charArray0[4] = '}';
      StrBuilder strBuilder2 = strBuilder0.appendFixedWidthPadRight((Object) strBuilder1, 0, 'V');
      charArray0[5] = 'g';
      charArray0[6] = 'a';
      strBuilder1.buffer = charArray0;
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder1.appendFixedWidthPadRight_original(strBuilder0, 47, '8');
    }

public void test30_dup3()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      int int0 = 989;
      strBuilder_StrBuilderReader0.mark(989);
      int int1 = strBuilder_StrBuilderReader0.read();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(989, 3, '9');
      StrMatcher strMatcher0 = StrMatcher.noneMatcher();
      int int2 = strBuilder0.indexOf(strMatcher0, (-1));
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder0.setCharAt((-1), 'w');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1705()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(2);
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((-888), (-888), '6');
      StrBuilder strBuilder2 = strBuilder1.appendFixedWidthPadRight((-1), (-1), '|');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -888
      strBuilder0.setLength((-888));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test523_dup1()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(26, 26, 'g');
      StrBuilder strBuilder2 = strBuilder0.trim();
      StrBuilder strBuilder3 = strBuilder2.appendFixedWidthPadRight((-1), (-1), '\"');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      char[] charArray0 = new char[8];
      charArray0[1] = 'g';
      charArray0[2] = 'g';
      charArray0[3] = 'g';
      charArray0[4] = 'g';
      StrBuilder strBuilder4 = strBuilder1.appendFixedWidthPadRight(116, 116, 'g');
      StrBuilder strBuilder5 = strBuilder1.appendFixedWidthPadRight(116, (-967), '\u0000');
      StrBuilder strBuilder6 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder6.validateRange(116, 5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test132()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(26, 26, 'g');
      StrBuilder strBuilder2 = strBuilder0.trim();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      char[] charArray0 = new char[8];
      charArray0[0] = 'g';
      charArray0[1] = 'g';
      charArray0[2] = 'g';
      charArray0[3] = 'g';
      charArray0[4] = 'g';
      charArray0[5] = 'g';
      charArray0[6] = 'g';
      charArray0[7] = 'g';
      int int0 = strMatcher0.isMatch(charArray0, (-2978), (-2978), 2);
      int int1 = strBuilder2.indexOf(strMatcher0, (-737));
      StrBuilder strBuilder3 = strBuilder0.appendNewLine();
      StrBuilder strBuilder4 = strBuilder1.appendFixedWidthPadRight(683, 27, '\\');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2499
      strBuilder4.validateIndex((-2499));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9508()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("ERe\"y7V@~ =r5A'3Yt+");
      int int0 = 0;
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(0, 3810, 'p');
      StrBuilder strBuilder2 = strBuilder0.appendFixedWidthPadRight(0, 2258, 'p');
      Reader reader0 = strBuilder2.asReader();
      StrMatcher strMatcher0 = StrMatcher.doubleQuoteMatcher();
      StrBuilder strBuilder3 = new StrBuilder('p');
      StrBuilder strBuilder4 = strBuilder2.deleteAll(strMatcher0);
      StrBuilder strBuilder5 = new StrBuilder(2);
      StrBuilder strBuilder6 = strBuilder5.appendNewLine();
      StrBuilder strBuilder7 = new StrBuilder();
      StrMatcher strMatcher1 = StrMatcher.charMatcher('p');
      StrBuilder strBuilder8 = strBuilder4.deleteFirst(strMatcher1);
      StrBuilder strBuilder9 = new StrBuilder("4.1");
      StrBuilder strBuilder10 = new StrBuilder();
      StrBuilder strBuilder11 = new StrBuilder("");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder7.new StrBuilderReader();
      Object object0 = new Object();
      int int1 = 2225;
      StrBuilder strBuilder12 = strBuilder3.setLength(2225);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1733
      strBuilder1.replace((-1733), 3810, "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12425()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("ERe\"y7V@~ =r5A'3Yt+");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(0, 3810, 'p');
      StrBuilder strBuilder2 = strBuilder0.appendFixedWidthPadRight(0, 2258, 'p');
      StrMatcher strMatcher0 = StrMatcher.doubleQuoteMatcher();
      StrMatcher strMatcher1 = StrMatcher.stringMatcher("");
      StrBuilder strBuilder3 = strBuilder2.append(0.0F);
      StrBuilder strBuilder4 = strBuilder2.appendPadding((-2552), 'p');
      StrBuilder strBuilder5 = new StrBuilder((-1130));
      StrBuilder strBuilder6 = new StrBuilder(0);
      StrMatcher strMatcher2 = StrMatcher.charMatcher('p');
      StrBuilder strBuilder7 = strBuilder4.deleteFirst(strMatcher0);
      StrBuilder strBuilder8 = new StrBuilder("ERe\"y7V@~ =r5A'3Yt+");
      StrBuilder strBuilder9 = new StrBuilder();
      StrBuilder strBuilder10 = new StrBuilder("");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder3.new StrBuilderReader();
      Object object0 = new Object();
      StrBuilder strBuilder11 = strBuilder7.appendFixedWidthPadRight((Object) strBuilder10, 0, 'i');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      Object object1 = strBuilder_StrBuilderTokenizer0.clone();
      char[] charArray0 = new char[0];
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder_StrBuilderReader0.read(charArray0, 5, 5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6057()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("ERe\"y7V@~ =r5A'3Yt+");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(0, 3810, 'p');
      StrBuilder strBuilder2 = strBuilder0.appendFixedWidthPadRight(0, 2258, 'p');
      StrBuilder strBuilder3 = strBuilder2.appendPadding((-2552), 'p');
      StrBuilder strBuilder4 = new StrBuilder((-2552));
      StrMatcher.CharMatcher strMatcher_CharMatcher0 = new StrMatcher.CharMatcher('X');
      StrBuilder strBuilder5 = strBuilder2.deleteFirst((StrMatcher) strMatcher_CharMatcher0);
      StrBuilder strBuilder6 = strBuilder5.replaceAll("ERe\"y7V@~ =r5A'3Yt+", "org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer");
      StrBuilder strBuilder7 = new StrBuilder();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("line.separator", 2258, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1410()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(26, 26, 'G');
      String string0 = "org.apache.commons.lang.text.StrBuilder$StrBuilderWriter";
      StrBuilder strBuilder2 = strBuilder1.append("org.apache.commons.lang.text.StrBuilder$StrBuilderWriter");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) "org.apache.commons.lang.text.StrBuilder$StrBuilderWriter");
      strBuilder_StrBuilderWriter0.close();
      char[] charArray0 = new char[5];
      charArray0[0] = '<';
      charArray0[1] = '|';
      charArray0[2] = '!';
      charArray0[3] = 'j';
      charArray0[4] = 'E';
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder2.replaceAll(strMatcher0, "org.apache.commons.lang.text.StrBuilder$StrBuilderWriter");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13835()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = new StrBuilder(1140);
      String string0 = strBuilder0.rightString(1140);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StrBuilder strBuilder2 = strBuilder0.appendFixedWidthPadRight((-44), (-44), ';');
      String string1 = strBuilder2.midString(0, 16);
      StrBuilder strBuilder3 = strBuilder1.append("");
      StrBuilder strBuilder4 = strBuilder0.append((float) (-44));
      StrBuilder strBuilder5 = new StrBuilder((-3092));
      StrBuilder strBuilder6 = strBuilder5.setNewLineText((String) null);
      StrBuilder strBuilder7 = new StrBuilder((-3092));
      char[] charArray0 = new char[1];
      charArray0[0] = ';';
      StrBuilder strBuilder8 = strBuilder1.append(charArray0);
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder strBuilder9 = strBuilder7.deleteFirst((StrMatcher) null);
      StringBuffer stringBuffer1 = new StringBuffer();
      IntStream intStream0 = stringBuffer0.chars();
      StrBuilder strBuilder10 = new StrBuilder("");
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      StrBuilder strBuilder11 = strBuilder8.appendFixedWidthPadRight(object0, 19, 'i');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -3092
      strBuilder3.insert((-3092), charArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6407()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(44);
      StringBuffer stringBuffer0 = new StringBuffer();
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder1.appendFixedWidthPadRight((-2345), 44, '(');
      String string0 = "qlT*@za35";
      StrBuilder strBuilder3 = strBuilder1.append("qlT*@za35");
      StrBuilder strBuilder4 = strBuilder0.append("qlT*@za35");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder3.appendFixedWidthPadRight_original(strBuilder1, 44, '(');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2994()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StringBuffer stringBuffer0 = new StringBuffer();
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StringBuffer stringBuffer1 = stringBuffer0.reverse();
      StrBuilder strBuilder2 = strBuilder0.appendFixedWidthPadRight_original(stringBuffer0, 57, '(');
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder1.new StrBuilderReader();
      boolean boolean0 = strBuilder_StrBuilderReader0.markSupported();
      Writer writer0 = strBuilder1.asWriter();
      StrBuilder strBuilder3 = strBuilder2.appendFixedWidthPadRight((Object) stringBuffer0, (-2226), '4');
      StrBuilder strBuilder4 = new StrBuilder(1309);
      StrBuilder strBuilder5 = new StrBuilder((-2226));
      StrBuilder strBuilder6 = new StrBuilder("");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder5.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 1309
      strBuilder0.insert(1309, object0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2490()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      StrBuilder strBuilder1 = strBuilder0.deleteAll('u');
      int int0 = (-2272);
      StrBuilder strBuilder2 = strBuilder0.appendFixedWidthPadRight((-2272), 9, 'u');
      StrBuilder strBuilder3 = strBuilder1.setNullText("");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -3936
      strBuilder2.charAt((-3936));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2018()  throws Throwable  {
    try {
      int int0 = 44;
      StrBuilder strBuilder0 = new StrBuilder(44);
      StringBuffer stringBuffer0 = new StringBuffer();
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      char char0 = '(';
      StrBuilder strBuilder2 = strBuilder0.appendFixedWidthPadRight((-2345), 44, '(');
      StrBuilder strBuilder3 = strBuilder0.append((float) 44);
      StrBuilder strBuilder4 = strBuilder3.setNewLineText("5 !");
      StrBuilder strBuilder5 = strBuilder4.insert(3, '(');
      char[] charArray0 = new char[0];
      StrBuilder strBuilder6 = strBuilder0.insert(3, charArray0);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.next();
      StrBuilder strBuilder7 = new StrBuilder(116);
      // Undeclared exception: java.util.NoSuchElementException
      // no message in exception (getMessage() returned null)
      strBuilder_StrBuilderTokenizer0.next();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test72()  throws Throwable  {
    try {
      String string0 = "org.apache.commons.lang.text.StrBuilder$StrBuilderReader";
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      char char0 = 'u';
      StrBuilder strBuilder1 = strBuilder0.deleteAll('u');
      char char1 = 'w';
      StrBuilder strBuilder2 = strBuilder0.appendFixedWidthPadRight(Integer.MAX_VALUE, (-2272), 'w');
      String string1 = "";
      StrBuilder strBuilder3 = strBuilder0.setNullText("");
      char char2 = strBuilder3.charAt(2);
      int int0 = (-3575);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder3.append(strBuilder2, (-3575), (-3575));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1742()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(5);
      String string0 = strBuilder0.leftString(32);
      StrBuilder strBuilder1 = strBuilder0.append("");
      int int0 = 2011;
      StrBuilder strBuilder2 = strBuilder1.appendFixedWidthPadRight((Object) strBuilder0, 2011, '\"');
      StrBuilder strBuilder3 = strBuilder0.deleteAll('\"');
      StrBuilder strBuilder4 = new StrBuilder("");
      StrBuilder strBuilder5 = strBuilder4.appendFixedWidthPadRight(1170, 108, '\"');
      char[] charArray0 = new char[6];
      charArray0[0] = '\"';
      charArray0[1] = '\"';
      charArray0[2] = '\"';
      charArray0[3] = '\"';
      charArray0[4] = '\"';
      charArray0[5] = '\"';
      char[] charArray1 = strBuilder5.getChars(charArray0);
      StrBuilder strBuilder6 = strBuilder1.deleteFirst("org.apache.commons.lang.text.StrMatcher$TrimMatcher");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 108
      strBuilder2.validateIndex(108);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1140()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((String) null);
      StrBuilder strBuilder1 = strBuilder0.append((char[]) null);
      int int0 = 4;
      String string0 = strBuilder0.rightString(4);
      StrBuilder strBuilder2 = strBuilder1.replaceFirst("wb/z^JWckt~@Beb(s", (String) null);
      StrBuilder strBuilder3 = strBuilder0.appendFixedWidthPadRight(4, 4, 't');
      char[] charArray0 = strBuilder2.getChars((char[]) null);
      StrBuilder strBuilder4 = strBuilder1.deleteFirst("wb/z^JWckt~@Beb(s");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1621
      strBuilder1.validateIndex((-1621));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test774()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      String string0 = strBuilder0.leftString(32);
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = strBuilder1.appendFixedWidthPadRight((Object) strBuilder0, (-1372), '\"');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1372
      strBuilder0.insert((-1372), (long) (-1372));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test46()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(5);
      String string0 = strBuilder0.leftString(32);
      StrBuilder strBuilder1 = strBuilder0.append("");
      StrBuilder strBuilder2 = strBuilder1.appendFixedWidthPadRight((Object) strBuilder0, 2011, '\"');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1372
      strBuilder0.insert((-1372), (long) (-1372));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34357()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.replaceFirst((String) null, (String) null);
      StrBuilder strBuilder2 = strBuilder1.appendFixedWidthPadRight(5, 5, '3');
      StrBuilder strBuilder3 = new StrBuilder("length must be valid");
      int int0 = 27;
      StrBuilder strBuilder4 = strBuilder1.append('D');
      char char0 = 'x';
      StrBuilder strBuilder5 = strBuilder4.deleteFirst('x');
      StrMatcher strMatcher0 = StrMatcher.tabMatcher();
      StrBuilder strBuilder6 = strBuilder4.replaceAll(strMatcher0, "length must be valid");
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder3.appendFixedWidthPadRight_original(strBuilder1, 27, 'D');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16858()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = strBuilder1.appendFixedWidthPadRight(5, 5, '3');
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = new StrBuilder("length must be valid");
      int int0 = 27;
      StrBuilder strBuilder5 = strBuilder1.append('D');
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder4.appendFixedWidthPadRight_original(strBuilder1, 27, 'z');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test922()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(0);
      String string0 = strBuilder0.leftString((-3453));
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = strBuilder0.appendFixedWidthPadRight((Object) "", 32, 'd');
      StrBuilder strBuilder3 = new StrBuilder((-3453));
      String string1 = "length must be valid";
      StrBuilder strBuilder4 = new StrBuilder("length must be valid");
      int int0 = 27;
      char char0 = ',';
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder0.appendFixedWidthPadRight_original(strBuilder4, 27, ',');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test85()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrBuilder strBuilder2 = strBuilder1.trim();
      String string0 = strBuilder_StrBuilderTokenizer0.nextToken();
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) null);
      strBuilder_StrBuilderWriter0.close();
      StrBuilder strBuilder3 = strBuilder0.append((-2703));
      String string1 = strBuilder0.substring(0);
      StrMatcher strMatcher0 = StrMatcher.doubleQuoteMatcher();
      StrBuilder strBuilder4 = strBuilder3.deleteFirst(strMatcher0);
      StrBuilder strBuilder5 = strBuilder3.appendFixedWidthPadRight((-3687), (-3687), ')');
      StrBuilder strBuilder6 = strBuilder1.append((long) (-3687));
      StrBuilder strBuilder7 = strBuilder4.clear();
      char[] charArray0 = new char[8];
      charArray0[0] = ')';
      charArray0[1] = ')';
      charArray0[2] = ')';
      charArray0[3] = ')';
      charArray0[4] = ')';
      charArray0[5] = ')';
      charArray0[6] = '4';
      charArray0[7] = '&';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // Invalid startIndex: -2703
      strBuilder_StrBuilderWriter0.write(charArray0, (-3687), (-2703));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test54()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((String) null);
      StrBuilder strBuilder1 = strBuilder0.append((char[]) null);
      String string0 = strBuilder0.rightString(4);
      StrBuilder strBuilder2 = strBuilder1.replaceFirst("wb/z^JWckt~@Beb(s", (String) null);
      StrBuilder strBuilder3 = strBuilder0.appendFixedWidthPadRight(4, 4, 't');
      char[] charArray0 = strBuilder2.getChars((char[]) null);
      StrBuilder strBuilder4 = strBuilder1.deleteFirst("wb/z^JWckt~@Beb(s");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1621
      strBuilder1.validateIndex((-1621));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6251()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      int int0 = StrBuilder.CAPACITY;
      String string0 = "K";
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance("K");
      StrBuilder strBuilder1 = new StrBuilder("K");
      StrBuilder strBuilder2 = new StrBuilder(57);
      StrBuilder strBuilder3 = strBuilder2.appendFixedWidthPadRight(27, (-649), '2');
      StrBuilder strBuilder4 = strBuilder0.appendFixedWidthPadRight(57, 27, '2');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object0 = new Object();
      StrBuilder strBuilder5 = strBuilder0.appendFixedWidthPadRight((Object) "K", 81, '2');
      StrMatcher strMatcher0 = StrMatcher.tabMatcher();
      int int1 = 301;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder0.replace(strMatcher0, "hR32*", 81, (-670), 301);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6138()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher("");
      StrBuilder strBuilder1 = new StrBuilder("");
      int int0 = 4;
      StrBuilder strBuilder2 = strBuilder0.appendFixedWidthPadRight(4, 416, 'e');
      StrBuilder strBuilder3 = strBuilder2.appendFixedWidthPadRight(4, 27, '[');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder1.new StrBuilderTokenizer();
      Object object0 = new Object();
      StrBuilder strBuilder4 = strBuilder2.appendFixedWidthPadRight((Object) strBuilder1, 2699, '2');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.replace((StrMatcher) null, "B[[N", 57, 3, (-885));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5874()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      int int0 = strBuilder0.hashCode();
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance();
      StrBuilder strBuilder1 = new StrBuilder(57);
      String string0 = strBuilder1.leftString(504);
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher("");
      StrBuilder strBuilder2 = new StrBuilder("");
      int int1 = 27;
      StrBuilder strBuilder3 = strBuilder2.appendFixedWidthPadRight(57, 27, '2');
      StrBuilder strBuilder4 = strBuilder3.appendFixedWidthPadRight(1854, 2449, '2');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      Object object0 = new Object();
      StrBuilder strBuilder5 = strBuilder0.appendFixedWidthPadRight(object0, 57, ',');
      String string1 = "length must be valid";
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder5.replace(strMatcher0, "length must be valid", 504, 57, 1854);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6935()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      int int0 = strBuilder0.hashCode();
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance("^[>Vb,r@H");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(3, 3, '=');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.next();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder0.new StrBuilderTokenizer();
      // Undeclared exception: java.util.NoSuchElementException
      // no message in exception (getMessage() returned null)
      strBuilder_StrBuilderTokenizer1.previous();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6758()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      StrBuilder strBuilder1 = strBuilder0.append(object0);
      StrBuilder strBuilder2 = strBuilder0.setLength(2);
      StrBuilder strBuilder3 = strBuilder0.appendFixedWidthPadRight((Object) strBuilder2, 2, '.');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder2.substring(44);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4771()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance();
      Object object0 = new Object();
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(" WNZ63");
      StrBuilder strBuilder1 = new StrBuilder("org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer");
      StrBuilder strBuilder2 = strBuilder1.appendFixedWidthPadRight(76, 5, '-');
      StrBuilder strBuilder3 = strBuilder2.appendFixedWidthPadRight(76, 5, '-');
      String string0 = strBuilder3.substring(4);
      StrBuilder strBuilder4 = strBuilder0.deleteAll(strMatcher0);
      StrBuilder strBuilder5 = strBuilder0.deleteFirst('-');
      String string1 = strBuilder0.leftString((-171));
      StrBuilder strBuilder6 = strBuilder4.deleteFirst("org.apache.commons.lang.text.StrBuilder");
      StrBuilder strBuilder7 = strBuilder1.appendFixedWidthPadRight(78, (-3520), '-');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 5
      strBuilder4.insert(5, '-');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7544()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("org.apache.commonslang.text.StrBuilder$StrBuilderWriter");
      StrBuilder strBuilder1 = new StrBuilder();
      StrMatcher strMatcher0 = StrMatcher.splitMatcher();
      String string0 = "FvnpBx+{";
      StringBuffer stringBuffer0 = new StringBuffer("FvnpBx+{");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.cloneReset();
      Object[] objectArray0 = new Object[5];
      objectArray0[0] = (Object) strBuilder0;
      objectArray0[1] = (Object) strBuilder_StrBuilderTokenizer0;
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder1.new StrBuilderTokenizer();
      char[] charArray0 = strBuilder0.toCharArray();
      StrTokenizer strTokenizer0 = StrTokenizer.getCSVInstance();
      StrBuilder strBuilder2 = strBuilder1.appendWithSeparators((Iterator) strTokenizer0, "gkc'}.D,6");
      int int0 = strBuilder1.capacity();
      char char0 = 'x';
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder0.appendFixedWidthPadRight_original(strBuilder_StrBuilderTokenizer1, 32, 'x');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test8252()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((-1852), (-1852), 'D');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.cloneReset();
      StrBuilder strBuilder2 = strBuilder1.append((Object) "-");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder0.new StrBuilderTokenizer();
      char[] charArray0 = strBuilder2.toCharArray();
      StrTokenizer strTokenizer0 = StrTokenizer.getCSVInstance();
      StrBuilder strBuilder3 = new StrBuilder("gkc'}.D,6");
      StrBuilder strBuilder4 = strBuilder3.appendWithSeparators((Iterator) strBuilder_StrBuilderTokenizer1, "gkc'}.D,6");
      StrBuilder strBuilder5 = new StrBuilder("Invalid offset: ");
      int int0 = strBuilder5.capacity();
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight_original(strBuilder0, (-1852), 'E');
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder4.new StrBuilderReader();
      StrBuilder strBuilder7 = new StrBuilder("gkc'}

public void test8252()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((-1852), (-1852), 'D');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.cloneReset();
      StrBuilder strBuilder2 = strBuilder1.append((Object) "-");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder0.new StrBuilderTokenizer();
      char[] charArray0 = strBuilder2.toCharArray();
      StrTokenizer strTokenizer0 = StrTokenizer.getCSVInstance();
      StrBuilder strBuilder3 = new StrBuilder("gkc'}.D,6");
      StrBuilder strBuilder4 = strBuilder3.appendWithSeparators((Iterator) strBuilder_StrBuilderTokenizer1, "gkc'}

public void test5579()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("', has a length less than 2");
      StringBuffer stringBuffer0 = new StringBuffer();
      StrBuilder strBuilder1 = new StrBuilder("', has a length less than 2");
      StrBuilder strBuilder2 = strBuilder1.appendFixedWidthPadRight(5, 44, '5');
      StrBuilder strBuilder3 = strBuilder2.clear();
      StrBuilder strBuilder4 = strBuilder0.appendWithSeparators((Object[]) null, "");
      char char0 = ',';
      StrBuilder strBuilder5 = strBuilder4.appendFixedWidthPadRight(1, 1, ',');
      StringBuffer stringBuffer1 = new StringBuffer("java.class.path");
      StrBuilder strBuilder6 = new StrBuilder();
      StrBuilder strBuilder7 = strBuilder0.replaceAll("length must be valid", "`j#',|SC,!i4");
      StrMatcher.CharMatcher strMatcher_CharMatcher0 = new StrMatcher.CharMatcher('O');
      StrBuilder strBuilder8 = new StrBuilder();
      char char1 = '/';
      int int0 = (-1109);
      StrBuilder strBuilder9 = strBuilder3.appendFixedWidthPadRight((-1109), 2024, '/');
      char[] charArray0 = new char[4];
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder4.new StrBuilderTokenizer();
      // Undeclared exception: java.util.NoSuchElementException
      // no message in exception (getMessage() returned null)
      strBuilder_StrBuilderTokenizer0.previous();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5519()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("', has a length less than 2");
      StringBuffer stringBuffer0 = new StringBuffer();
      StrBuilder strBuilder1 = new StrBuilder("', has a length less than 2");
      StrBuilder strBuilder2 = strBuilder1.appendFixedWidthPadRight(5, 44, '5');
      StrBuilder strBuilder3 = strBuilder2.clear();
      StrBuilder strBuilder4 = strBuilder0.appendWithSeparators((Object[]) null, "");
      StrBuilder strBuilder5 = strBuilder4.appendFixedWidthPadRight(1, 1, ',');
      StringBuffer stringBuffer1 = new StringBuffer("java.class.path");
      StrBuilder strBuilder6 = new StrBuilder();
      StrBuilder strBuilder7 = strBuilder0.replaceAll("length must be valid", "`j#',|SC,!i4");
      StrMatcher.CharMatcher strMatcher_CharMatcher0 = new StrMatcher.CharMatcher('O');
      StrBuilder strBuilder8 = strBuilder4.deleteFirst((StrMatcher) strMatcher_CharMatcher0);
      StrBuilder strBuilder9 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder4.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.next();
      StrBuilder strBuilder10 = strBuilder8.appendFixedWidthPadRight((-1109), 2024, '/');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder2.new StrBuilderTokenizer();
      Object object1 = strBuilder_StrBuilderTokenizer1.cloneReset();
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder6.appendFixedWidthPadRight_original(object1, 32, ',');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4320()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("', has a length less than 2");
      StringBuffer stringBuffer0 = new StringBuffer();
      StrBuilder strBuilder1 = new StrBuilder("', has a length less than 2");
      StrBuilder strBuilder2 = strBuilder1.appendFixedWidthPadRight(5, 44, '5');
      StrBuilder strBuilder3 = strBuilder2.clear();
      StrBuilder strBuilder4 = strBuilder0.appendWithSeparators((Object[]) null, "");
      StrBuilder strBuilder5 = strBuilder4.appendFixedWidthPadRight(1, 1, ',');
      StringBuffer stringBuffer1 = new StringBuffer("java.class.path");
      StrBuilder strBuilder6 = new StrBuilder();
      StrBuilder strBuilder7 = strBuilder0.replaceAll("length must be valid", "`j#',|SC,!i4");
      StrMatcher.CharMatcher strMatcher_CharMatcher0 = new StrMatcher.CharMatcher('O');
      StrBuilder strBuilder8 = strBuilder4.deleteFirst((StrMatcher) strMatcher_CharMatcher0);
      StrBuilder strBuilder9 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder4.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.next();
      StrBuilder strBuilder10 = strBuilder8.appendFixedWidthPadRight((-1109), 2024, '/');
      char[] charArray0 = new char[4];
      charArray0[0] = '/';
      charArray0[1] = ',';
      charArray0[2] = ',';
      charArray0[3] = 'W';
      StrBuilder strBuilder11 = strBuilder10.append(charArray0);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.flush();
      int int0 = strBuilder3.lastIndexOf("", 1);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 2024
      strBuilder9.getChars(1, 2024, charArray0, 7);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test556()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((-1852), (-1852), 'D');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.cloneReset();
      Object object1 = strBuilder_StrBuilderTokenizer0.clone();
      StrBuilder strBuilder2 = strBuilder0.append(object1);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder1.new StrBuilderTokenizer();
      char[] charArray0 = strBuilder1.toCharArray();
      String string0 = "length must be valid";
      StrBuilder strBuilder3 = new StrBuilder("length must be valid");
      StrBuilder strBuilder4 = new StrBuilder("length must be valid");
      int int0 = strBuilder2.capacity();
      char char0 = 'J';
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      strBuilder2.appendFixedWidthPadRight_original((Object) null, 44, 'J');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test187()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      char[] charArray0 = strBuilder0.toCharArray();
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder1 = strBuilder0.deleteAll((StrMatcher) strMatcher_NoMatcher0);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder0.new StrBuilderTokenizer();
      Object[] objectArray0 = new Object[5];
      objectArray0[0] = (Object) strBuilder_StrBuilderTokenizer0;
      objectArray0[1] = (Object) strMatcher0;
      objectArray0[2] = (Object) "";
      objectArray0[3] = (Object) strMatcher_NoMatcher0;
      objectArray0[4] = (Object) strMatcher_NoMatcher0;
      StrBuilder strBuilder2 = strBuilder0.appendWithSeparators(objectArray0, "os.arch");
      StrBuilder strBuilder3 = new StrBuilder();
      int int0 = 131;
      StrBuilder strBuilder4 = strBuilder0.appendFixedWidthPadRight(131, 131, ' ');
      StrBuilder strBuilder5 = strBuilder4.ensureCapacity(0);
      Reader reader0 = strBuilder5.asReader();
      StringBuffer stringBuffer0 = new StringBuffer("[=]R");
      StrBuilder strBuilder6 = new StrBuilder();
      Object object0 = new Object();
      // Undeclared exception: java.util.NoSuchElementException
      // no message in exception (getMessage() returned null)
      strBuilder_StrBuilderTokenizer0.previous();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30_dup4()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((-1852), (-1852), 'D');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.cloneReset();
      StrBuilder strBuilder2 = strBuilder1.append((Object) "-");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder0.new StrBuilderTokenizer();
      char[] charArray0 = strBuilder2.toCharArray();
      StrTokenizer strTokenizer0 = StrTokenizer.getCSVInstance();
      StrBuilder strBuilder3 = new StrBuilder("gkc'}.D,6");
      StrBuilder strBuilder4 = strBuilder3.appendWithSeparators((Iterator) strBuilder_StrBuilderTokenizer1, "gkc'}

public void test20124()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("', has a length less than 2");
      StrBuilder strBuilder1 = new StrBuilder("', has a length less than 2");
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder2.appendNewLine();
      StrMatcher strMatcher0 = StrMatcher.spaceMatcher();
      int int0 = 12;
      char char0 = '!';
      StrBuilder strBuilder4 = strBuilder1.appendFixedWidthPadRight(12, 12, '!');
      StrBuilder strBuilder5 = strBuilder4.deleteFirst(strMatcher0);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StrMatcher strMatcher1 = strBuilder_StrBuilderTokenizer0.getQuoteMatcher();
      StrBuilder strBuilder6 = new StrBuilder();
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder0.appendFixedWidthPadRight_original(strBuilder4, 12, '!');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1331()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((-1852), (-1852), 'D');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrBuilder strBuilder2 = strBuilder1.setNullText("");
      Object object0 = strBuilder_StrBuilderTokenizer0.cloneReset();
      StrBuilder strBuilder3 = strBuilder1.append((Object) "-");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder strBuilder5 = strBuilder0.ensureCapacity(2209);
      StrBuilder strBuilder6 = new StrBuilder();
      StrBuilder strBuilder7 = strBuilder4.append((float) (-2678));
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.toCharArray(38, (-653));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}