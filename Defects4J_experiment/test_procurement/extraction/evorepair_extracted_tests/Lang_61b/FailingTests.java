// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.io.Reader;
import java.io.Writer;
import java.lang.System;
import java.nio.Buffer;
import java.nio.CharBuffer;
import java.util.Collection;
import java.util.Comparator;
import java.util.Iterator;
import java.util.LinkedList;
import java.util.List;
import java.util.ListIterator;
import java.util.function.Consumer;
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

public class FailingTests {

public void test3063()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(0, 4173, 'y');
      boolean boolean0 = strBuilder0.startsWith("1.3");
      StringBuffer stringBuffer0 = strBuilder0.toStringBuffer();
      StrMatcher strMatcher0 = StrMatcher.stringMatcher("1.3");
      StrBuilder strBuilder2 = strBuilder0.replaceAll(strMatcher0, "1.3");
      int int0 = 48;
      StrBuilder strBuilder3 = strBuilder1.deleteCharAt(48);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.next();
      StrBuilder strBuilder4 = strBuilder0.appendFixedWidthPadLeft(object0, 4173, 'y');
      StrTokenizer strTokenizer0 = strBuilder0.asTokenizer();
      int int1 = strBuilder4.indexOf("0I[aA:PT");
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      strBuilder3.replaceAll("/y(6", "/y(6");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4774()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      char[] charArray0 = new char[0];
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder3 = strBuilder1.deleteFirst(strMatcher0);
      StrBuilder strBuilder4 = strBuilder1.deleteAll("(Fs");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder4.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4518()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = strBuilder1.deleteAll_original("(Fs");
      StrBuilder strBuilder3 = strBuilder1.setLength(1);
      Writer writer0 = strBuilder0.asWriter();
      String string0 = "org.apache.commons.lang.text.StrBuilder$StrBuilderReader";
      StrBuilder strBuilder4 = strBuilder3.deleteAll("8");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -732
      strBuilder3.validateRange((-732), 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5508()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.deleteFirst("");
      StrMatcher strMatcher0 = StrMatcher.splitMatcher();
      StrBuilder strBuilder2 = strBuilder1.setLength(92);
      boolean boolean0 = strBuilder0.contains("1~Q(=x>+,#dNiV");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder2.new StrBuilderWriter();
      Writer writer0 = strBuilder1.asWriter();
      strBuilder_StrBuilderWriter0.write((-831));
      StrBuilder strBuilder3 = new StrBuilder();
      String string0 = "";
      Reader reader0 = strBuilder3.asReader();
      StrBuilder strBuilder4 = strBuilder0.deleteAll("1~Q(=x>+,#dNiV");
      StrBuilder strBuilder5 = strBuilder2.deleteFirst("");
      String string1 = strBuilder3.toString();
      int int0 = 43;
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      strBuilder_StrBuilderTokenizer0.forEachRemaining((Consumer) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5325()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      StrBuilder strBuilder3 = strBuilder1.deleteAll("(Fs");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.replaceAll("(Fs", "@ig+b.9Y{w;-`-px");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5406()  throws Throwable  {
    try {
      String string0 = "lL";
      StrBuilder strBuilder0 = new StrBuilder("lL");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst("lL");
      char[] charArray0 = new char[6];
      charArray0[0] = ' ';
      charArray0[1] = 'J';
      charArray0[2] = '+';
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      int int0 = (-24);
      strBuilder_StrBuilderWriter0.write((-24));
      StrBuilder strBuilder2 = strBuilder1.deleteAll("lL");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -24
      strBuilder1.insert((-24), "`T#?v[}$%K");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3261()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(9);
      String string0 = strBuilder0.rightString((-2806));
      StrBuilder strBuilder1 = strBuilder0.setLength(48);
      boolean boolean0 = strBuilder0.contains("");
      StrBuilder strBuilder2 = new StrBuilder((-2806));
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.deleteAll((String) null);
      StrBuilder strBuilder5 = strBuilder1.setLength(1706);
      StrBuilder strBuilder6 = strBuilder1.deleteFirst("Invalid startIndex: ");
      String string1 = strBuilder6.toString();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1500
      strBuilder4.insert((-1500), 'j');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3509()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("ws");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "ws");
      StrBuilder strBuilder2 = new StrBuilder("ws");
      StrBuilder strBuilder3 = strBuilder1.deleteAll("ws");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.replaceAll("ws", "^@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5113()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      int int0 = 0;
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = strBuilder0.insert(0, (Object) strBuilder1);
      StrBuilder strBuilder3 = strBuilder2.deleteAll_original((String) null);
      StrBuilder strBuilder4 = strBuilder2.deleteAll_original("(Fs");
      StrBuilder strBuilder5 = new StrBuilder();
      StrBuilder strBuilder6 = strBuilder2.deleteAll("(Fs");
      StrMatcher strMatcher0 = StrMatcher.stringMatcher("org.apache.commons.lang.text.StrBuilder");
      int int1 = strBuilder6.lastIndexOf(strMatcher0, 0);
      StrBuilder strBuilder7 = strBuilder2.deleteFirst("os!RG$nK&6Prxy|w");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -377
      strBuilder7.delete((-377), (-377));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3164()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      StrBuilder strBuilder3 = strBuilder1.deleteAll("(Fs");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2651()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.deleteFirst("");
      StrMatcher strMatcher0 = StrMatcher.splitMatcher();
      int int0 = strBuilder1.indexOf(strMatcher0);
      StrBuilder strBuilder2 = strBuilder0.minimizeCapacity();
      int int1 = 102;
      int int2 = strBuilder0.indexOf('^', 102);
      StrBuilder strBuilder3 = strBuilder0.setNewLineText("");
      int int3 = strBuilder0.indexOf("Rb:XJTwhk", 102);
      StrBuilder strBuilder4 = strBuilder0.append(true);
      StrMatcher strMatcher1 = null;
      StrBuilder strBuilder5 = strBuilder2.replaceFirst((StrMatcher) null, "Rb:XJTwhk");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder2.insert((-1), (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2317()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("Yj7bUr");
      StrBuilder strBuilder1 = strBuilder0.replaceAll_original("Yj7bUr", "Yj7bUr");
      int int0 = 3;
      StrBuilder strBuilder2 = strBuilder1.setLength(3);
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance("Yj7bUr");
      StrBuilder strBuilder3 = new StrBuilder("Yj7bUr");
      StrBuilder strBuilder4 = strBuilder2.deleteAll("Yj7bUr");
      StrBuilder strBuilder5 = new StrBuilder((-500));
      String string0 = strBuilder0.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher(" }]T");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.replace((StrMatcher) strMatcher_StringMatcher0, "Y_lSYTKV~O \"~Y;Z{+", 63, 0, 57);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2041()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      StrBuilder strBuilder3 = strBuilder1.deleteAll("(Fs");
      char[] charArray0 = new char[2];
      charArray0[0] = 'w';
      charArray0[1] = '/';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder3.getChars(340, 0, charArray0, 340);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1683()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(117);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder3 = strBuilder1.setLength(3832);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]");
      String string1 = strBuilder0.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder3.new StrBuilderWriter();
      StrMatcher strMatcher0 = strTokenizer0.getTrimmerMatcher();
      int int0 = strBuilder3.indexOf(strMatcher0);
      StrBuilder strBuilder5 = strBuilder1.replaceFirst("StrTokenizer[not tokenized yet]", "[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder6 = new StrBuilder(1068);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      strBuilder4.indexOf("AF%5Y;H");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1327()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = strBuilder1.deleteAll_original("(Fs");
      StrBuilder strBuilder3 = strBuilder2.deleteAll('');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrBuilder strBuilder4 = new StrBuilder("4cqUl8L+K?7#(4");
      char[] charArray0 = new char[5];
      charArray0[0] = '';
      charArray0[1] = 'L';
      charArray0[2] = '';
      charArray0[3] = '';
      charArray0[4] = '';
      StrBuilder strBuilder5 = strBuilder0.replaceAll("9.f{7S^lxEH0Bb", "9.f{7S^lxEH0Bb");
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher("");
      int int0 = strBuilder3.lastIndexOf(strMatcher0, 3633);
      StringBuffer stringBuffer0 = strBuilder4.toStringBuffer();
      int int1 = strBuilder5.indexOf(strMatcher0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.replace(483, 3633, "hJ6fU");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1107()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(0);
      int int0 = strBuilder0.indexOf((StrMatcher) null, (-1151));
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('H');
      boolean boolean0 = strBuilder0.startsWith("I`M6@Ya<R{(fw?}0$j|");
      StrTokenizer strTokenizer0 = strBuilder0.asTokenizer();
      StrBuilder strBuilder2 = strBuilder0.replaceFirst('y', 'y');
      StrBuilder strBuilder3 = strBuilder2.clear();
      StrBuilder strBuilder4 = strBuilder3.append(false);
      char[] charArray0 = new char[0];
      StrBuilder strBuilder5 = strBuilder1.insert(0, charArray0);
      String string0 = "";
      StrBuilder strBuilder6 = strBuilder0.replaceAll("=yDkb@5[mr>K(p|'V%X", "");
      int int1 = strBuilder6.lastIndexOf((StrMatcher) null, 3633);
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder strBuilder7 = strBuilder1.append((double) 0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1151
      strBuilder7.toCharArray((-1151), (-1151));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1043()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(0);
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      int int0 = 308;
      StrBuilder strBuilder1 = new StrBuilder(0);
      StrBuilder strBuilder2 = strBuilder1.deleteFirst((String) null);
      StrBuilder strBuilder3 = strBuilder2.setLength(238);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder4 = new StrBuilder("/JFc+P4mv");
      StrBuilder strBuilder5 = new StrBuilder();
      StrBuilder strBuilder6 = strBuilder5.deleteAll("/JFc+P4mv");
      StrBuilder strBuilder7 = new StrBuilder(833);
      String string0 = strBuilder5.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder2.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher(" }]T");
      String string1 = "z3M5LRK}O~1I";
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder6.replace((StrMatcher) null, "z3M5LRK}O~1I", 20, 63, (-1649));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test879()  throws Throwable  {
    try {
      String string0 = "*/l1=^P;)Ich>h9t*z";
      StrBuilder strBuilder0 = new StrBuilder("*/l1=^P;)Ich>h9t*z");
      StrBuilder strBuilder1 = strBuilder0.setLength(912);
      StrBuilder strBuilder2 = strBuilder1.deleteAll("*/l1=^P;)Ich>h9t*z");
      int int0 = 115;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder1.append("*/l1=^P;)Ich>h9t*z", (-2364), (-2364));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test698()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("Invalid startIndex: ");
      StrBuilder strBuilder1 = new StrBuilder("Invalid startIndex: ");
      StrBuilder strBuilder2 = strBuilder1.append(false);
      StrBuilder strBuilder3 = strBuilder1.appendPadding(4, 'K');
      boolean boolean0 = strBuilder1.equals(strBuilder0);
      int int0 = 806;
      StrBuilder strBuilder4 = strBuilder0.replaceFirst("Invalid startIndex: ", "Invalid startIndex: ");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 806
      strBuilder0.insert(806, true);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test326()  throws Throwable  {
    try {
      String string0 = "\\Mdv5e";
      StrBuilder strBuilder0 = new StrBuilder("Mdv5e");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      long long0 = strBuilder_StrBuilderReader0.skip(0L);
      StrBuilder strBuilder1 = strBuilder0.reverse();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.write((String) null);
      char[] charArray0 = new char[4];
      charArray0[0] = '?';
      charArray0[1] = 'u';
      charArray0[2] = 's';
      charArray0[3] = '8';
      int int0 = (-12);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // Invalid startIndex: -12
      strBuilder_StrBuilderWriter0.write(charArray0, 31, (-12));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test103()  throws Throwable  {
    try {
      String string0 = "Yj7bUr";
      StrBuilder strBuilder0 = new StrBuilder("Yj7bUr");
      StrBuilder strBuilder1 = strBuilder0.replaceAll_original("Yj7bUr", "Yj7bUr");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2459
      strBuilder1.setLength((-2459));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test93()  throws Throwable  {
    try {
      String string0 = "(Fs";
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      int int0 = 0;
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = strBuilder1.deleteAll_original("(Fs");
      StrBuilder strBuilder3 = strBuilder2.deleteAll('');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setDelimiterString("4cqUl8L+K?7#(4");
      StrBuilder strBuilder4 = strBuilder3.appendWithSeparators((Iterator) strTokenizer0, "HXZx}~5N2rx2ww");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      int int1 = 116;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("(Fs", (-1883), 108);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test79()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("Invalid startIndex: ");
      StrBuilder strBuilder1 = strBuilder0.clear();
      StrBuilder strBuilder2 = strBuilder1.append(true);
      StrBuilder strBuilder3 = strBuilder1.appendPadding(4, 'K');
      boolean boolean0 = strBuilder1.equals(strBuilder0);
      int int0 = 806;
      StrBuilder strBuilder4 = strBuilder0.replaceFirst("Invalid startIndex: ", "Invalid startIndex: ");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 806
      strBuilder0.insert(806, true);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test49()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(0);
      int int0 = strBuilder0.indexOf((StrMatcher) null, (-1151));
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('H');
      boolean boolean0 = strBuilder0.startsWith("I`M6@Ya<R{(fw?}0$j|");
      StrTokenizer strTokenizer0 = strBuilder0.asTokenizer();
      StrBuilder strBuilder2 = strBuilder0.replaceFirst('y', 'y');
      StrBuilder strBuilder3 = strBuilder2.clear();
      char[] charArray0 = new char[0];
      StrBuilder strBuilder4 = strBuilder1.insert(0, charArray0);
      String string0 = "";
      StrBuilder strBuilder5 = strBuilder0.replaceAll("=yDkb@5[mr>K(p|'V%X", "");
      int int1 = strBuilder5.lastIndexOf((StrMatcher) null, 3633);
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder strBuilder6 = strBuilder1.append((double) 0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1151
      strBuilder6.toCharArray((-1151), (-1151));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test13()  throws Throwable  {
    try {
      String string0 = ",;\\emgJ sDUJZ";
      StrBuilder strBuilder0 = new StrBuilder(",;emgJ sDUJZ");
      StrBuilder strBuilder1 = strBuilder0.deleteAll_original(",;emgJ sDUJZ");
      int int0 = 0;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 0
      strBuilder1.charAt(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test11()  throws Throwable  {
    try {
      String string0 = "*/l1=^P;)Ich>h9t*z";
      StrBuilder strBuilder0 = new StrBuilder("*/l1=^P;)Ich>h9t*z");
      int int0 = 0;
      boolean boolean0 = false;
      char[] charArray0 = new char[2];
      charArray0[0] = 'a';
      charArray0[1] = ' ';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder0.getChars(3205, 0, charArray0, 321);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test9()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(117);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder3 = strBuilder1.setLength(3832);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]");
      String string1 = strBuilder0.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder3.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder5 = strBuilder3.replace((StrMatcher) strMatcher_StringMatcher0, "Invalid offset: ", 117, 3832, 117);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("StrTokenizer[not tokenized yet]", 3832, (-1419));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test6()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrBuilder strBuilder1 = strBuilder0.setLength(32);
      StrBuilder strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW");
      StrBuilder strBuilder3 = strBuilder2.deleteFirst("_`sM 7'}LmkW");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.substring(273);
    }

public void test5325()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      StrBuilder strBuilder3 = strBuilder1.deleteAll("(Fs");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.replaceAll("(Fs", "@ig+b.9Y{w;-`-px");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5406()  throws Throwable  {
    try {
      String string0 = "lL";
      StrBuilder strBuilder0 = new StrBuilder("lL");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst("lL");
      char[] charArray0 = new char[6];
      charArray0[0] = ' ';
      charArray0[1] = 'J';
      charArray0[2] = '+';
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      int int0 = (-24);
      strBuilder_StrBuilderWriter0.write((-24));
      StrBuilder strBuilder2 = strBuilder1.deleteAll("lL");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -24
      strBuilder1.insert((-24), "`T#?v[}$%K");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3509()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("ws");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "ws");
      StrBuilder strBuilder2 = new StrBuilder("ws");
      StrBuilder strBuilder3 = strBuilder1.deleteAll("ws");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.replaceAll("ws", "^@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5113()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      int int0 = 0;
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = strBuilder0.insert(0, (Object) strBuilder1);
      StrBuilder strBuilder3 = strBuilder2.deleteAll_original((String) null);
      StrBuilder strBuilder4 = strBuilder2.deleteAll_original("(Fs");
      StrBuilder strBuilder5 = new StrBuilder();
      StrBuilder strBuilder6 = strBuilder2.deleteAll("(Fs");
      StrMatcher strMatcher0 = StrMatcher.stringMatcher("org.apache.commons.lang.text.StrBuilder");
      int int1 = strBuilder6.lastIndexOf(strMatcher0, 0);
      StrBuilder strBuilder7 = strBuilder2.deleteFirst("os!RG$nK&6Prxy|w");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -377
      strBuilder7.delete((-377), (-377));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3164()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      StrBuilder strBuilder3 = strBuilder1.deleteAll("(Fs");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2651()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.deleteFirst("");
      StrMatcher strMatcher0 = StrMatcher.splitMatcher();
      int int0 = strBuilder1.indexOf(strMatcher0);
      StrBuilder strBuilder2 = strBuilder0.minimizeCapacity();
      int int1 = 102;
      int int2 = strBuilder0.indexOf('^', 102);
      StrBuilder strBuilder3 = strBuilder0.setNewLineText("");
      int int3 = strBuilder0.indexOf("Rb:XJTwhk", 102);
      StrBuilder strBuilder4 = strBuilder0.append(true);
      StrMatcher strMatcher1 = null;
      StrBuilder strBuilder5 = strBuilder2.replaceFirst((StrMatcher) null, "Rb:XJTwhk");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder2.insert((-1), (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2317()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("Yj7bUr");
      StrBuilder strBuilder1 = strBuilder0.replaceAll_original("Yj7bUr", "Yj7bUr");
      int int0 = 3;
      StrBuilder strBuilder2 = strBuilder1.setLength(3);
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance("Yj7bUr");
      StrBuilder strBuilder3 = new StrBuilder("Yj7bUr");
      StrBuilder strBuilder4 = strBuilder2.deleteAll("Yj7bUr");
      StrBuilder strBuilder5 = new StrBuilder((-500));
      String string0 = strBuilder0.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher(" }]T");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.replace((StrMatcher) strMatcher_StringMatcher0, "Y_lSYTKV~O \"~Y;Z{+", 63, 0, 57);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2041()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      StrBuilder strBuilder3 = strBuilder1.deleteAll("(Fs");
      char[] charArray0 = new char[2];
      charArray0[0] = 'w';
      charArray0[1] = '/';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder3.getChars(340, 0, charArray0, 340);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1683()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(117);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder3 = strBuilder1.setLength(3832);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]");
      String string1 = strBuilder0.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder3.new StrBuilderWriter();
      StrMatcher strMatcher0 = strTokenizer0.getTrimmerMatcher();
      int int0 = strBuilder3.indexOf(strMatcher0);
      StrBuilder strBuilder5 = strBuilder1.replaceFirst("StrTokenizer[not tokenized yet]", "[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder6 = new StrBuilder(1068);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      strBuilder4.indexOf("AF%5Y;H");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1327()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = strBuilder1.deleteAll_original("(Fs");
      StrBuilder strBuilder3 = strBuilder2.deleteAll('');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrBuilder strBuilder4 = new StrBuilder("4cqUl8L+K?7#(4");
      char[] charArray0 = new char[5];
      charArray0[0] = '';
      charArray0[1] = 'L';
      charArray0[2] = '';
      charArray0[3] = '';
      charArray0[4] = '';
      StrBuilder strBuilder5 = strBuilder0.replaceAll("9.f{7S^lxEH0Bb", "9.f{7S^lxEH0Bb");
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher("");
      int int0 = strBuilder3.lastIndexOf(strMatcher0, 3633);
      StringBuffer stringBuffer0 = strBuilder4.toStringBuffer();
      int int1 = strBuilder5.indexOf(strMatcher0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.replace(483, 3633, "hJ6fU");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1107()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(0);
      int int0 = strBuilder0.indexOf((StrMatcher) null, (-1151));
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('H');
      boolean boolean0 = strBuilder0.startsWith("I`M6@Ya<R{(fw?}0$j|");
      StrTokenizer strTokenizer0 = strBuilder0.asTokenizer();
      StrBuilder strBuilder2 = strBuilder0.replaceFirst('y', 'y');
      StrBuilder strBuilder3 = strBuilder2.clear();
      StrBuilder strBuilder4 = strBuilder3.append(false);
      char[] charArray0 = new char[0];
      StrBuilder strBuilder5 = strBuilder1.insert(0, charArray0);
      String string0 = "";
      StrBuilder strBuilder6 = strBuilder0.replaceAll("=yDkb@5[mr>K(p|'V%X", "");
      int int1 = strBuilder6.lastIndexOf((StrMatcher) null, 3633);
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder strBuilder7 = strBuilder1.append((double) 0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1151
      strBuilder7.toCharArray((-1151), (-1151));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1043()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(0);
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      int int0 = 308;
      StrBuilder strBuilder1 = new StrBuilder(0);
      StrBuilder strBuilder2 = strBuilder1.deleteFirst((String) null);
      StrBuilder strBuilder3 = strBuilder2.setLength(238);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder4 = new StrBuilder("/JFc+P4mv");
      StrBuilder strBuilder5 = new StrBuilder();
      StrBuilder strBuilder6 = strBuilder5.deleteAll("/JFc+P4mv");
      StrBuilder strBuilder7 = new StrBuilder(833);
      String string0 = strBuilder5.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder2.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher(" }]T");
      String string1 = "z3M5LRK}O~1I";
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder6.replace((StrMatcher) null, "z3M5LRK}O~1I", 20, 63, (-1649));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test879()  throws Throwable  {
    try {
      String string0 = "*/l1=^P;)Ich>h9t*z";
      StrBuilder strBuilder0 = new StrBuilder("*/l1=^P;)Ich>h9t*z");
      StrBuilder strBuilder1 = strBuilder0.setLength(912);
      StrBuilder strBuilder2 = strBuilder1.deleteAll("*/l1=^P;)Ich>h9t*z");
      int int0 = 115;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder1.append("*/l1=^P;)Ich>h9t*z", (-2364), (-2364));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test698()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("Invalid startIndex: ");
      StrBuilder strBuilder1 = new StrBuilder("Invalid startIndex: ");
      StrBuilder strBuilder2 = strBuilder1.append(false);
      StrBuilder strBuilder3 = strBuilder1.appendPadding(4, 'K');
      boolean boolean0 = strBuilder1.equals(strBuilder0);
      int int0 = 806;
      StrBuilder strBuilder4 = strBuilder0.replaceFirst("Invalid startIndex: ", "Invalid startIndex: ");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 806
      strBuilder0.insert(806, true);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test326()  throws Throwable  {
    try {
      String string0 = "\\Mdv5e";
      StrBuilder strBuilder0 = new StrBuilder("Mdv5e");
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      long long0 = strBuilder_StrBuilderReader0.skip(0L);
      StrBuilder strBuilder1 = strBuilder0.reverse();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.write((String) null);
      char[] charArray0 = new char[4];
      charArray0[0] = '?';
      charArray0[1] = 'u';
      charArray0[2] = 's';
      charArray0[3] = '8';
      int int0 = (-12);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // Invalid startIndex: -12
      strBuilder_StrBuilderWriter0.write(charArray0, 31, (-12));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test103()  throws Throwable  {
    try {
      String string0 = "Yj7bUr";
      StrBuilder strBuilder0 = new StrBuilder("Yj7bUr");
      StrBuilder strBuilder1 = strBuilder0.replaceAll_original("Yj7bUr", "Yj7bUr");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2459
      strBuilder1.setLength((-2459));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test93()  throws Throwable  {
    try {
      String string0 = "(Fs";
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      int int0 = 0;
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = strBuilder1.deleteAll_original("(Fs");
      StrBuilder strBuilder3 = strBuilder2.deleteAll('');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setDelimiterString("4cqUl8L+K?7#(4");
      StrBuilder strBuilder4 = strBuilder3.appendWithSeparators((Iterator) strTokenizer0, "HXZx}~5N2rx2ww");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      int int1 = 116;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("(Fs", (-1883), 108);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3164()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      StrBuilder strBuilder3 = strBuilder1.deleteAll("(Fs");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2651()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.deleteFirst("");
      StrMatcher strMatcher0 = StrMatcher.splitMatcher();
      int int0 = strBuilder1.indexOf(strMatcher0);
      StrBuilder strBuilder2 = strBuilder0.minimizeCapacity();
      int int1 = 102;
      int int2 = strBuilder0.indexOf('^', 102);
      StrBuilder strBuilder3 = strBuilder0.setNewLineText("");
      int int3 = strBuilder0.indexOf("Rb:XJTwhk", 102);
      StrBuilder strBuilder4 = strBuilder0.append(true);
      StrMatcher strMatcher1 = null;
      StrBuilder strBuilder5 = strBuilder2.replaceFirst((StrMatcher) null, "Rb:XJTwhk");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder2.insert((-1), (-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2317()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("Yj7bUr");
      StrBuilder strBuilder1 = strBuilder0.replaceAll_original("Yj7bUr", "Yj7bUr");
      int int0 = 3;
      StrBuilder strBuilder2 = strBuilder1.setLength(3);
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance("Yj7bUr");
      StrBuilder strBuilder3 = new StrBuilder("Yj7bUr");
      StrBuilder strBuilder4 = strBuilder2.deleteAll("Yj7bUr");
      StrBuilder strBuilder5 = new StrBuilder((-500));
      String string0 = strBuilder0.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher(" }]T");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.replace((StrMatcher) strMatcher_StringMatcher0, "Y_lSYTKV~O \"~Y;Z{+", 63, 0, 57);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2041()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      StrBuilder strBuilder3 = strBuilder1.deleteAll("(Fs");
      char[] charArray0 = new char[2];
      charArray0[0] = 'w';
      charArray0[1] = '/';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder3.getChars(340, 0, charArray0, 340);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1683()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(117);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder3 = strBuilder1.setLength(3832);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]");
      String string1 = strBuilder0.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder3.new StrBuilderWriter();
      StrMatcher strMatcher0 = strTokenizer0.getTrimmerMatcher();
      int int0 = strBuilder3.indexOf(strMatcher0);
      StrBuilder strBuilder5 = strBuilder1.replaceFirst("StrTokenizer[not tokenized yet]", "[Defects4J_BugReport_Violation]");
      StrBuilder strBuilder6 = new StrBuilder(1068);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      strBuilder4.indexOf("AF%5Y;H");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1327()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = strBuilder1.deleteAll_original("(Fs");
      StrBuilder strBuilder3 = strBuilder2.deleteAll('');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrBuilder strBuilder4 = new StrBuilder("4cqUl8L+K?7#(4");
      char[] charArray0 = new char[5];
      charArray0[0] = '';
      charArray0[1] = 'L';
      charArray0[2] = '';
      charArray0[3] = '';
      charArray0[4] = '';
      StrBuilder strBuilder5 = strBuilder0.replaceAll("9.f{7S^lxEH0Bb", "9.f{7S^lxEH0Bb");
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher("");
      int int0 = strBuilder3.lastIndexOf(strMatcher0, 3633);
      StringBuffer stringBuffer0 = strBuilder4.toStringBuffer();
      int int1 = strBuilder5.indexOf(strMatcher0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.replace(483, 3633, "hJ6fU");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1107()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(0);
      int int0 = strBuilder0.indexOf((StrMatcher) null, (-1151));
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('H');
      boolean boolean0 = strBuilder0.startsWith("I`M6@Ya<R{(fw?}0$j|");
      StrTokenizer strTokenizer0 = strBuilder0.asTokenizer();
      StrBuilder strBuilder2 = strBuilder0.replaceFirst('y', 'y');
      StrBuilder strBuilder3 = strBuilder2.clear();
      StrBuilder strBuilder4 = strBuilder3.append(false);
      char[] charArray0 = new char[0];
      StrBuilder strBuilder5 = strBuilder1.insert(0, charArray0);
      String string0 = "";
      StrBuilder strBuilder6 = strBuilder0.replaceAll("=yDkb@5[mr>K(p|'V%X", "");
      int int1 = strBuilder6.lastIndexOf((StrMatcher) null, 3633);
      StringBuffer stringBuffer0 = strBuilder1.toStringBuffer();
      StrBuilder strBuilder7 = strBuilder1.append((double) 0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1151
      strBuilder7.toCharArray((-1151), (-1151));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1043()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(0);
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      int int0 = 308;
      StrBuilder strBuilder1 = new StrBuilder(0);
      StrBuilder strBuilder2 = strBuilder1.deleteFirst((String) null);
      StrBuilder strBuilder3 = strBuilder2.setLength(238);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder4 = new StrBuilder("/JFc+P4mv");
      StrBuilder strBuilder5 = new StrBuilder();
      StrBuilder strBuilder6 = strBuilder5.deleteAll("/JFc+P4mv");
      StrBuilder strBuilder7 = new StrBuilder(833);
      String string0 = strBuilder5.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder2.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher(" }]T");
      String string1 = "z3M5LRK}O~1I";
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder6.replace((StrMatcher) null, "z3M5LRK}O~1I", 20, 63, (-1649));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4144()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("ws");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "ws");
      StrBuilder strBuilder2 = strBuilder1.deleteAll("ws");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder2.replaceAll("ws", "^@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4678()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "ws");
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = strBuilder2.minimizeCapacity();
      boolean boolean0 = strBuilder0.equals(strBuilder2);
      Writer writer0 = strBuilder0.asWriter();
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      StrBuilder strBuilder4 = new StrBuilder("");
      StrBuilder strBuilder5 = strBuilder4.append((double) 0);
      StrBuilder strBuilder6 = strBuilder3.append('{');
      int int0 = strBuilder2.indexOf("");
      LinkedList<Object> linkedList0 = new LinkedList<Object>();
      StrBuilder strBuilder7 = new StrBuilder();
      StrBuilder strBuilder8 = strBuilder7.deleteAll("");
      StrBuilder strBuilder9 = strBuilder5.deleteFirst("");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder5.substring(3816);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1854()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrBuilder strBuilder1 = strBuilder0.setLength(32);
      StrBuilder strBuilder2 = new StrBuilder("StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder3 = strBuilder2.minimizeCapacity();
      boolean boolean0 = strBuilder3.equals(strBuilder0);
      StrBuilder strBuilder4 = strBuilder3.insert(0, 0);
      StrMatcher strMatcher0 = StrMatcher.noneMatcher();
      StrBuilder strBuilder5 = strBuilder1.deleteFirst(strMatcher0);
      StrBuilder strBuilder6 = strBuilder0.append((double) 0);
      char char0 = '\\';
      StrBuilder strBuilder7 = strBuilder6.append('\\');
      StrBuilder strBuilder8 = strBuilder0.deleteAll("}4");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder2.new StrBuilderWriter();
      String string1 = null;
      strBuilder_StrBuilderWriter0.write((String) null, 0, 0);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder8.new StrBuilderWriter();
      strBuilder_StrBuilderWriter1.write((String) null);
      Collection<Object> collection0 = null;
      int int0 = 931;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -435
      strBuilder4.insert((-435), (char[]) null, 1082, 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1674()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrBuilder strBuilder1 = new StrBuilder(32);
      StrBuilder strBuilder2 = strBuilder1.setLength(32);
      StrBuilder strBuilder3 = strBuilder0.deleteAll("1.3");
      StrBuilder strBuilder4 = strBuilder1.deleteFirst((String) null);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.substring(3816);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test573()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("P&o|N]#=w*z");
      StrBuilder strBuilder1 = strBuilder0.replaceFirst("P&o|N]#=w*z", "P&o|N]#=w*z");
      Object[] objectArray0 = new Object[5];
      objectArray0[0] = (Object) strBuilder1;
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.cloneReset();
      objectArray0[1] = object0;
      objectArray0[2] = (Object) "P&o|N]#=w*z";
      objectArray0[3] = (Object) strBuilder1;
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getQuoteMatcher();
      int int0 = strBuilder0.indexOf(strMatcher0, 0);
      objectArray0[4] = (Object) "P&o|N]#=w*z";
      StrBuilder strBuilder2 = strBuilder0.appendWithSeparators(objectArray0, ">66EVUj2gX$_?kyG");
      StrBuilder strBuilder3 = strBuilder1.appendWithSeparators((Collection) null, "?V");
      StrBuilder strBuilder4 = strBuilder0.insert(0, 'L');
      StrMatcher strMatcher1 = StrMatcher.spaceMatcher();
      StrBuilder strBuilder5 = strBuilder0.deleteAll(strMatcher1);
      int int1 = strBuilder0.length();
      StrBuilder strBuilder6 = new StrBuilder(301);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder6.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.flush();
      StrBuilder strBuilder7 = strBuilder6.replaceFirst('3', '{');
      StrBuilder strBuilder8 = strBuilder4.deleteAll_original("P&o|N]#=w*z");
      char[] charArray0 = new char[9];
      charArray0[0] = 'L';
      charArray0[1] = '3';
      charArray0[2] = 'L';
      charArray0[3] = '{';
      charArray0[4] = '3';
      charArray0[5] = 't';
      charArray0[6] = 'L';
      charArray0[7] = 'L';
      charArray0[8] = 'L';
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder_StrBuilderTokenizer0.tokenize(charArray0, 0, 324);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test477()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.replaceFirst("2XTMP',j", "2XTMP',j");
      char[] charArray0 = new char[8];
      charArray0[0] = '\'';
      charArray0[1] = '-';
      charArray0[2] = '+';
      charArray0[3] = 'z';
      charArray0[4] = ' ';
      charArray0[5] = 'Z';
      charArray0[6] = 'c';
      charArray0[7] = 's';
      StrMatcher.TrimMatcher strMatcher_TrimMatcher0 = new StrMatcher.TrimMatcher();
      StrBuilder strBuilder2 = strBuilder0.deleteFirst((StrMatcher) strMatcher_TrimMatcher0);
      StrMatcher strMatcher0 = StrMatcher.trimMatcher();
      StrBuilder strBuilder3 = strBuilder1.deleteFirst(strMatcher0);
      int int0 = 8;
      StrBuilder strBuilder4 = strBuilder3.appendPadding(8, '-');
      StrBuilder strBuilder5 = strBuilder4.replaceFirst("Windows 9", "org.apache.commons.lang.text.StrBuilder");
      int int1 = (-391);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // Invalid startIndex: 32
      strBuilder5.append(charArray0, (-391), 32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test453()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("/\"]-UYnqg[");
      StrBuilder strBuilder1 = strBuilder0.deleteAll_original("/\"]-UYnqg[");
      int int0 = (-5003);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -5003
      strBuilder0.insert((-5003), true);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test69()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      StrMatcher.CharMatcher strMatcher_CharMatcher0 = new StrMatcher.CharMatcher('n');
      char[] charArray0 = new char[3];
      charArray0[0] = 'n';
      charArray0[1] = 'n';
      StrBuilder strBuilder1 = strBuilder0.append(2569.69F);
      charArray0[2] = 'n';
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      boolean boolean0 = strBuilder0.contains((StrMatcher) strMatcher_CharMatcher0);
      boolean boolean1 = strBuilder_StrBuilderReader0.ready();
      StrBuilder strBuilder2 = new StrBuilder("S $b");
      StrBuilder strBuilder3 = strBuilder2.minimizeCapacity();
      boolean boolean2 = strBuilder0.equals(strBuilder2);
      StrBuilder strBuilder4 = strBuilder3.insert(0, 0);
      StrBuilder strBuilder5 = strBuilder4.deleteFirst(strMatcher0);
      StrBuilder strBuilder6 = strBuilder2.append(752.64);
      StrBuilder strBuilder7 = strBuilder2.append('\\');
      StrBuilder strBuilder8 = strBuilder3.deleteAll("S $b");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder3.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.write("S $b");
      Collection<Object> collection0 = null;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 931
      strBuilder2.insert(931, charArray0, 0, (-1169));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test57()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("h&U)PxRY");
      StrBuilder strBuilder1 = strBuilder0.clear();
      int int0 = 0;
      char[] charArray0 = new char[4];
      charArray0[0] = 'n';
      charArray0[1] = '8';
      charArray0[2] = 'D';
      charArray0[3] = '}';
      StrBuilder strBuilder2 = strBuilder0.append(charArray0, 0, 0);
      StrMatcher strMatcher0 = StrMatcher.singleQuoteMatcher();
      StrBuilder strBuilder3 = strBuilder2.replaceAll(strMatcher0, "h&U)PxRY");
      StrBuilder strBuilder4 = strBuilder0.appendFixedWidthPadRight(0, 0, 'k');
      StrBuilder strBuilder5 = strBuilder4.deleteFirst('D');
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight((Object) "h&U)PxRY", 2362, '}');
      StrBuilder strBuilder7 = strBuilder5.setNullText("h&U)PxRY");
      StrBuilder strBuilder8 = strBuilder7.appendNewLine();
      int int1 = 0;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder4.append("", (-164), 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test53()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("P&o|N]#=w*z");
      StrBuilder strBuilder1 = strBuilder0.replaceFirst("", "P&o|N]#=w*z");
      Object[] objectArray0 = new Object[5];
      objectArray0[0] = (Object) strBuilder1;
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.cloneReset();
      objectArray0[1] = object0;
      objectArray0[2] = (Object) "P&o|N]#=w*z";
      objectArray0[3] = (Object) strBuilder1;
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getQuoteMatcher();
      int int0 = strBuilder0.indexOf(strMatcher0, 0);
      objectArray0[4] = (Object) "";
      StrBuilder strBuilder2 = strBuilder0.appendWithSeparators(objectArray0, ">66EVUj2gX$_?kyG");
      StrBuilder strBuilder3 = strBuilder1.appendWithSeparators((Collection) null, "?V");
      StrBuilder strBuilder4 = strBuilder0.insert(0, 'L');
      StrMatcher strMatcher1 = StrMatcher.spaceMatcher();
      StrBuilder strBuilder5 = strBuilder0.deleteAll(strMatcher1);
      int int1 = strBuilder0.length();
      StrBuilder strBuilder6 = new StrBuilder(301);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder6.new StrBuilderWriter();
      strBuilder_StrBuilderWriter0.flush();
      StrBuilder strBuilder7 = strBuilder6.replaceFirst('3', '{');
      StrBuilder strBuilder8 = strBuilder4.deleteAll_original("");
      char[] charArray0 = new char[9];
      charArray0[0] = 'L';
      charArray0[1] = '3';
      charArray0[2] = 'L';
      charArray0[3] = '{';
      charArray0[4] = '3';
      charArray0[5] = 't';
      charArray0[6] = 'L';
      charArray0[7] = 'L';
      charArray0[8] = 'L';
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder_StrBuilderTokenizer0.tokenize(charArray0, 0, 324);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test51()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(346);
      StrBuilder strBuilder1 = strBuilder0.append((-2895L));
      int int0 = 0;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder0.validateRange(346, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test21()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(117);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder3 = strBuilder1.setLength(3832);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]");
      String string1 = strBuilder0.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder3.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder5 = strBuilder3.replace((StrMatcher) strMatcher_StringMatcher0, "Invalid offset: ", 117, 3832, 117);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("StrTokenizer[not tokenized yet]", 3832, (-1419));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test18()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrBuilder strBuilder1 = strBuilder0.setLength(32);
      StrBuilder strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW");
      StrBuilder strBuilder3 = strBuilder2.deleteFirst("_`sM 7'}LmkW");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.substring(273);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test6()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      char[] charArray0 = new char[0];
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder3 = strBuilder1.deleteFirst(strMatcher0);
      StrBuilder strBuilder4 = strBuilder1.deleteAll("(Fs");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder4.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrBuilder strBuilder1 = strBuilder0.setLength(32);
      StrBuilder strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW");
      char[] charArray0 = new char[0];
      strBuilder2.buffer = charArray0;
      String string1 = strBuilder2.midString((-1334), (-1334));
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      StrBuilder strBuilder3 = strBuilder1.deleteAll("]ED");
      strBuilder_StrBuilderReader0.close();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -328
      strBuilder1.charAt((-328));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test6_dup1()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      char[] charArray0 = new char[0];
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder3 = strBuilder1.deleteFirst(strMatcher0);
      StrBuilder strBuilder4 = strBuilder1.deleteAll("(Fs");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder4.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrBuilder strBuilder1 = strBuilder0.setLength(32);
      StrBuilder strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW");
      char[] charArray0 = new char[0];
      strBuilder2.buffer = charArray0;
      String string1 = strBuilder2.midString((-1334), (-1334));
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      StrBuilder strBuilder3 = strBuilder1.deleteAll("]ED");
      strBuilder_StrBuilderReader0.close();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -328
      strBuilder1.charAt((-328));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1007()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = strBuilder1.deleteAll("(Fs");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder2.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3104()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder strBuilder1 = strBuilder0.setLength(32);
      String string0 = strBuilder0.midString(5, 4);
      StrBuilder strBuilder2 = strBuilder1.deleteAll("\u0000\u0000\u0000\u0000");
      int int0 = strBuilder2.indexOf("\u0000\u0000\u0000\u0000");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder1.insert((-1), 5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1243()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = strBuilder1.deleteAll("(Fs");
      StrBuilder strBuilder3 = strBuilder2.deleteAll(")");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 1717
      strBuilder0.insert(1717, 0.0F);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1216()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrBuilder strBuilder1 = strBuilder0.setLength(32);
      StrBuilder strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW");
      char[] charArray0 = new char[0];
      strBuilder2.buffer = charArray0;
      String string1 = strBuilder2.midString((-1334), (-1334));
      StrBuilder strBuilder3 = strBuilder0.deleteAll(">{{-YB(j?%7SXi&");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder strBuilder5 = new StrBuilder(">{{-YB(j?%7SXi&");
      int int0 = strBuilder5.indexOf('Q');
      StrBuilder strBuilder6 = strBuilder0.replaceFirst("t%nS.ID&lJ@b]^]a^^N", "t%nS.ID&lJ@b]^]a^^N");
      int int1 = strBuilder3.indexOf("", (-1));
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder0.insert(18, true);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1020()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder1.deleteAll("(Fs");
      StrBuilder strBuilder4 = strBuilder1.deleteFirst("HP-UX");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -242
      strBuilder2.substring((-242));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test624()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      int int0 = 808;
      StringBuffer stringBuffer0 = new StringBuffer(808);
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder1.deleteFirst((String) null);
      StrTokenizer strTokenizer0 = strBuilder2.asTokenizer();
      StrBuilder strBuilder3 = new StrBuilder("po[#9kC90G");
      String string0 = strBuilder1.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("");
      char[] charArray0 = new char[3];
      charArray0[0] = 'W';
      charArray0[1] = 'c';
      charArray0[2] = 'c';
      int int1 = 2444;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // Invalid startIndex: 2444
      strBuilder_StrBuilderWriter0.write(charArray0, 808, 2444);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test99()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      char[] charArray0 = new char[9];
      charArray0[0] = ']';
      charArray0[1] = 'u';
      charArray0[2] = '?';
      charArray0[3] = '5';
      strBuilder_StrBuilderWriter0.write(0);
      charArray0[4] = '/';
      charArray0[5] = 'g';
      char char0 = 'T';
      StrBuilder strBuilder1 = strBuilder0.append("KL#]P'3+:oq04}");
      int int0 = 1173;
      String string0 = "org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer";
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 1173
      strBuilder1.insert(1173, "org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test37()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.deleteAll_original("org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      StrBuilder strBuilder2 = strBuilder0.append(5710.36F);
      StrBuilder strBuilder3 = strBuilder1.insert(0, (Object) "org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      int int0 = (-1727);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1727
      strBuilder3.delete((-1727), (-1727));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test12()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      char[] charArray0 = new char[0];
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder3 = strBuilder1.deleteFirst(strMatcher0);
      StrBuilder strBuilder4 = strBuilder1.deleteAll("(Fs");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder4.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test9()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(117);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder3 = strBuilder1.setLength(3832);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]");
      String string1 = strBuilder0.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder3.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder5 = strBuilder3.replace((StrMatcher) strMatcher_StringMatcher0, "Invalid offset: ", 117, 3832, 117);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("StrTokenizer[not tokenized yet]", 3832, (-1419));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test6()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrBuilder strBuilder1 = strBuilder0.setLength(32);
      StrBuilder strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW");
      StrBuilder strBuilder3 = strBuilder2.deleteFirst("_`sM 7'}LmkW");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.substring(273);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrBuilder strBuilder1 = strBuilder0.setLength(32);
      StrBuilder strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW");
      char[] charArray0 = new char[0];
      strBuilder2.buffer = charArray0;
      String string1 = strBuilder2.midString((-1334), (-1334));
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      StrBuilder strBuilder3 = strBuilder1.deleteAll("]ED");
      strBuilder_StrBuilderReader0.close();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -328
      strBuilder1.charAt((-328));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test1216()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrBuilder strBuilder1 = strBuilder0.setLength(32);
      StrBuilder strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW");
      char[] charArray0 = new char[0];
      strBuilder2.buffer = charArray0;
      String string1 = strBuilder2.midString((-1334), (-1334));
      StrBuilder strBuilder3 = strBuilder0.deleteAll(">{{-YB(j?%7SXi&");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder strBuilder5 = new StrBuilder(">{{-YB(j?%7SXi&");
      int int0 = strBuilder5.indexOf('Q');
      StrBuilder strBuilder6 = strBuilder0.replaceFirst("t%nS.ID&lJ@b]^]a^^N", "t%nS.ID&lJ@b]^]a^^N");
      int int1 = strBuilder3.indexOf("", (-1));
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder0.insert(18, true);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1020()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder1.deleteAll("(Fs");
      StrBuilder strBuilder4 = strBuilder1.deleteFirst("HP-UX");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -242
      strBuilder2.substring((-242));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test624()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      int int0 = 808;
      StringBuffer stringBuffer0 = new StringBuffer(808);
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder1.deleteFirst((String) null);
      StrTokenizer strTokenizer0 = strBuilder2.asTokenizer();
      StrBuilder strBuilder3 = new StrBuilder("po[#9kC90G");
      String string0 = strBuilder1.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("");
      char[] charArray0 = new char[3];
      charArray0[0] = 'W';
      charArray0[1] = 'c';
      charArray0[2] = 'c';
      int int1 = 2444;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // Invalid startIndex: 2444
      strBuilder_StrBuilderWriter0.write(charArray0, 808, 2444);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test99()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      char[] charArray0 = new char[9];
      charArray0[0] = ']';
      charArray0[1] = 'u';
      charArray0[2] = '?';
      charArray0[3] = '5';
      strBuilder_StrBuilderWriter0.write(0);
      charArray0[4] = '/';
      charArray0[5] = 'g';
      char char0 = 'T';
      StrBuilder strBuilder1 = strBuilder0.append("KL#]P'3+:oq04}");
      int int0 = 1173;
      String string0 = "org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer";
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 1173
      strBuilder1.insert(1173, "org.apache.commons.lang.text.StrBuilder$StrBuilderTokenizer");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test37()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.deleteAll_original("org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      StrBuilder strBuilder2 = strBuilder0.append(5710.36F);
      StrBuilder strBuilder3 = strBuilder1.insert(0, (Object) "org.apache.commons.lang.text.StrBuilder$StrBuilderReader");
      int int0 = (-1727);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1727
      strBuilder3.delete((-1727), (-1727));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test12()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      char[] charArray0 = new char[0];
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder3 = strBuilder1.deleteFirst(strMatcher0);
      StrBuilder strBuilder4 = strBuilder1.deleteAll("(Fs");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder4.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test9()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(117);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder3 = strBuilder1.setLength(3832);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]");
      String string1 = strBuilder0.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder3.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder5 = strBuilder3.replace((StrMatcher) strMatcher_StringMatcher0, "Invalid offset: ", 117, 3832, 117);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("StrTokenizer[not tokenized yet]", 3832, (-1419));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test6()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrBuilder strBuilder1 = strBuilder0.setLength(32);
      StrBuilder strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW");
      StrBuilder strBuilder3 = strBuilder2.deleteFirst("_`sM 7'}LmkW");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.substring(273);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrBuilder strBuilder1 = strBuilder0.setLength(32);
      StrBuilder strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW");
      char[] charArray0 = new char[0];
      strBuilder2.buffer = charArray0;
      String string1 = strBuilder2.midString((-1334), (-1334));
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      StrBuilder strBuilder3 = strBuilder1.deleteAll("]ED");
      strBuilder_StrBuilderReader0.close();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -328
      strBuilder1.charAt((-328));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      char[] charArray0 = new char[0];
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder3 = strBuilder1.deleteFirst(strMatcher0);
      StrBuilder strBuilder4 = strBuilder1.deleteAll("(Fs");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder4.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test9()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(117);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StringBuffer stringBuffer0 = new StringBuffer((CharSequence) "StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder1 = strBuilder0.append(stringBuffer0);
      StrBuilder strBuilder2 = strBuilder0.deleteFirst("StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder3 = strBuilder1.setLength(3832);
      StrTokenizer strTokenizer0 = strBuilder1.asTokenizer();
      StrBuilder strBuilder4 = strBuilder1.deleteAll("StrTokenizer[not tokenized yet]");
      String string1 = strBuilder0.getNewLineText();
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder3.new StrBuilderWriter();
      StrMatcher.StringMatcher strMatcher_StringMatcher0 = new StrMatcher.StringMatcher("StrTokenizer[not tokenized yet]");
      StrBuilder strBuilder5 = strBuilder3.replace((StrMatcher) strMatcher_StringMatcher0, "Invalid offset: ", 117, 3832, 117);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // startIndex must be valid
      strBuilder_StrBuilderWriter0.write("StrTokenizer[not tokenized yet]", 3832, (-1419));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test6()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrBuilder strBuilder1 = strBuilder0.setLength(32);
      StrBuilder strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW");
      StrBuilder strBuilder3 = strBuilder2.deleteFirst("_`sM 7'}LmkW");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder1.substring(273);
    }

public void test2379()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("ws");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "ws");
      StrBuilder strBuilder2 = new StrBuilder("ws");
      StrBuilder strBuilder3 = strBuilder1.deleteAll("ws");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.replaceAll("ws", "^@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test15()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      StrBuilder strBuilder3 = strBuilder1.deleteAll("(Fs");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2993()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      strBuilder1.size = 4;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.deleteAll("(Fs");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4804()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(3374);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      CharBuffer charBuffer0 = CharBuffer.allocate(340);
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) charBuffer0);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder0.new StrBuilderWriter();
      int int0 = strBuilder0.indexOf("");
      int int1 = strBuilder0.indexOf("java.class.version", 57);
      StrBuilder strBuilder1 = new StrBuilder(1185);
      StrBuilder strBuilder2 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 33
      strBuilder2.insert(33, (double) 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4593()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("ws");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "ws");
      String string0 = "*it5jM\\uhk!D ";
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) string0);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder0.new StrBuilderWriter();
      int int0 = strBuilder0.indexOf("?s W");
      StrBuilder strBuilder2 = strBuilder0.deleteAll(string0);
      StrBuilder strBuilder3 = strBuilder0.deleteFirst("jc)C3#VvssNG>N:!!f_");
      StrMatcher.CharMatcher strMatcher_CharMatcher0 = new StrMatcher.CharMatcher('l');
      StrBuilder strBuilder4 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 953
      strBuilder4.charAt(953);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3786()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("ws");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "ws");
      int int0 = strBuilder1.indexOf("&", 2);
      StrBuilder strBuilder2 = new StrBuilder(445);
      StrBuilder strBuilder3 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 4
      strBuilder3.insert(4, (double) 445);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3752()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.append('%');
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder1.deleteAll((String) null);
      int int0 = strBuilder3.indexOf((String) null, (-1648));
      StrBuilder strBuilder4 = new StrBuilder(445);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder1.insert((-1), (double) 445);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1799()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StringBuffer stringBuffer0 = new StringBuffer("`");
      StrBuilder strBuilder1 = new StrBuilder("end < start");
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder1.deleteAll_original("end < start");
      StrBuilder strBuilder4 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 32
      strBuilder4.insert(32, 0.0F);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1149()  throws Throwable  {
    try {
      String string0 = "M+%S9";
      StrBuilder strBuilder0 = new StrBuilder("M+%S9");
      StrBuilder strBuilder1 = strBuilder0.replaceAll_original("M+%S9", "M+%S9");
      StringBuffer stringBuffer0 = new StringBuffer("`");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) "M+%S9");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder1.new StrBuilderWriter();
      int int0 = strBuilder1.indexOf("M+%S9");
      StrBuilder strBuilder2 = strBuilder1.deleteCharAt(0);
      StrBuilder strBuilder3 = strBuilder1.deleteAll((String) null);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      String string1 = strBuilder_StrBuilderTokenizer0.getContent();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder2.delete(Integer.MAX_VALUE, Integer.MAX_VALUE);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test699()  throws Throwable  {
    try {
      String string0 = "M+%S9";
      StrBuilder strBuilder0 = new StrBuilder("M+%S9");
      StrBuilder strBuilder1 = strBuilder0.replaceAll_original("M+%S9", (String) null);
      StringBuffer stringBuffer0 = new StringBuffer("`");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) "M+%S9");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder1.new StrBuilderWriter();
      int int0 = strBuilder1.indexOf((String) null);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder1.deleteCharAt((-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test290()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.append('0');
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      char[] charArray0 = new char[7];
      charArray0[0] = '0';
      charArray0[1] = '0';
      charArray0[2] = '0';
      charArray0[3] = '0';
      char char0 = 'I';
      StringBuffer stringBuffer0 = new StringBuffer("end < start");
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) stringBuffer0);
      charArray0[4] = 'I';
      charArray0[5] = '0';
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder0.new StrBuilderWriter();
      String string0 = "os.name";
      int int0 = strBuilder1.indexOf("os.name");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder1.deleteCharAt((-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test97()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      Collection<StrBuilder> collection0 = null;
      String string0 = "}:`W\\aT\"A$O8";
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance("}:`WaT\"A$O8");
      StrBuilder strBuilder1 = strBuilder0.appendWithSeparators((Iterator) strTokenizer0, (String) null);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.cloneReset();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getDelimiterMatcher();
      StrBuilder strBuilder2 = strBuilder0.replaceFirst(strMatcher0, "");
      LinkedList<Object> linkedList0 = null;
      linkedList0 = new LinkedList<Object>((Collection<?>) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      StrBuilder strBuilder3 = strBuilder1.deleteAll("(Fs");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2993()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      strBuilder1.size = 4;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.deleteAll("(Fs");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4804()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(3374);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      CharBuffer charBuffer0 = CharBuffer.allocate(340);
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) charBuffer0);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder0.new StrBuilderWriter();
      int int0 = strBuilder0.indexOf("");
      int int1 = strBuilder0.indexOf("java.class.version", 57);
      StrBuilder strBuilder1 = new StrBuilder(1185);
      StrBuilder strBuilder2 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 33
      strBuilder2.insert(33, (double) 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4593()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("ws");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "ws");
      String string0 = "*it5jM\\uhk!D ";
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) string0);
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder0.new StrBuilderWriter();
      int int0 = strBuilder0.indexOf("?s W");
      StrBuilder strBuilder2 = strBuilder0.deleteAll(string0);
      StrBuilder strBuilder3 = strBuilder0.deleteFirst("jc)C3#VvssNG>N:!!f_");
      StrMatcher.CharMatcher strMatcher_CharMatcher0 = new StrMatcher.CharMatcher('l');
      StrBuilder strBuilder4 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 953
      strBuilder4.charAt(953);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3786()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("ws");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "ws");
      int int0 = strBuilder1.indexOf("&", 2);
      StrBuilder strBuilder2 = new StrBuilder(445);
      StrBuilder strBuilder3 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 4
      strBuilder3.insert(4, (double) 445);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3752()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.append('%');
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder1.deleteAll((String) null);
      int int0 = strBuilder3.indexOf((String) null, (-1648));
      StrBuilder strBuilder4 = new StrBuilder(445);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder1.insert((-1), (double) 445);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1799()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StringBuffer stringBuffer0 = new StringBuffer("`");
      StrBuilder strBuilder1 = new StrBuilder("end < start");
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder1.deleteAll_original("end < start");
      StrBuilder strBuilder4 = new StrBuilder();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 32
      strBuilder4.insert(32, 0.0F);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1149()  throws Throwable  {
    try {
      String string0 = "M+%S9";
      StrBuilder strBuilder0 = new StrBuilder("M+%S9");
      StrBuilder strBuilder1 = strBuilder0.replaceAll_original("M+%S9", "M+%S9");
      StringBuffer stringBuffer0 = new StringBuffer("`");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) "M+%S9");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder1.new StrBuilderWriter();
      int int0 = strBuilder1.indexOf("M+%S9");
      StrBuilder strBuilder2 = strBuilder1.deleteCharAt(0);
      StrBuilder strBuilder3 = strBuilder1.deleteAll((String) null);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      String string1 = strBuilder_StrBuilderTokenizer0.getContent();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // end < start
      strBuilder2.delete(Integer.MAX_VALUE, Integer.MAX_VALUE);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test699()  throws Throwable  {
    try {
      String string0 = "M+%S9";
      StrBuilder strBuilder0 = new StrBuilder("M+%S9");
      StrBuilder strBuilder1 = strBuilder0.replaceAll_original("M+%S9", (String) null);
      StringBuffer stringBuffer0 = new StringBuffer("`");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder1.new StrBuilderWriter();
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) "M+%S9");
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder1.new StrBuilderWriter();
      int int0 = strBuilder1.indexOf((String) null);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder1.deleteCharAt((-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test290()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.append('0');
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter0 = strBuilder0.new StrBuilderWriter();
      char[] charArray0 = new char[7];
      charArray0[0] = '0';
      charArray0[1] = '0';
      charArray0[2] = '0';
      charArray0[3] = '0';
      char char0 = 'I';
      StringBuffer stringBuffer0 = new StringBuffer("end < start");
      Writer writer0 = strBuilder_StrBuilderWriter0.append((CharSequence) stringBuffer0);
      charArray0[4] = 'I';
      charArray0[5] = '0';
      StrBuilder.StrBuilderWriter strBuilder_StrBuilderWriter1 = strBuilder0.new StrBuilderWriter();
      String string0 = "os.name";
      int int0 = strBuilder1.indexOf("os.name");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1
      strBuilder1.deleteCharAt((-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test97()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      Collection<StrBuilder> collection0 = null;
      String string0 = "}:`W\\aT\"A$O8";
      StrTokenizer strTokenizer0 = StrTokenizer.getTSVInstance("}:`WaT\"A$O8");
      StrBuilder strBuilder1 = strBuilder0.appendWithSeparators((Iterator) strTokenizer0, (String) null);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.cloneReset();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getDelimiterMatcher();
      StrBuilder strBuilder2 = strBuilder0.replaceFirst(strMatcher0, "");
      LinkedList<Object> linkedList0 = null;
      linkedList0 = new LinkedList<Object>((Collection<?>) null);
    }

public void test6_dup2()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("(Fs");
      StrBuilder strBuilder1 = strBuilder0.insert(0, (Object) "(Fs");
      StrBuilder strBuilder2 = new StrBuilder("(Fs");
      char[] charArray0 = new char[0];
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder3 = strBuilder1.deleteFirst(strMatcher0);
      StrBuilder strBuilder4 = strBuilder1.deleteAll("(Fs");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder4.replaceAll("(Fs", "@ig+b.9Y{w;-`L-Vpx");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(32);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      String string0 = strBuilder_StrBuilderTokenizer0.toString();
      StrBuilder strBuilder1 = strBuilder0.setLength(32);
      StrBuilder strBuilder2 = strBuilder0.deleteAll("_`sM 7'}LmkW");
      char[] charArray0 = new char[0];
      strBuilder2.buffer = charArray0;
      String string1 = strBuilder2.midString((-1334), (-1334));
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder0.new StrBuilderReader();
      StrBuilder strBuilder3 = strBuilder1.deleteAll("]ED");
      strBuilder_StrBuilderReader0.close();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -328
      strBuilder1.charAt((-328));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33()  throws Throwable  {
    try {
      int int0 = 0;
      StrBuilder strBuilder0 = new StrBuilder(0);
      char[] charArray0 = new char[3];
      charArray0[0] = 'X';
      charArray0[1] = 'V';
      charArray0[2] = '#';
      strBuilder0.buffer = charArray0;
      StrBuilder strBuilder1 = strBuilder0.append((-2930L));
      StrBuilder strBuilder2 = strBuilder0.insert(0, (Object) strBuilder1);
      StrBuilder strBuilder3 = strBuilder0.deleteAll_original("");
      StrMatcher strMatcher0 = StrMatcher.charMatcher('9');
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      strBuilder3.replaceAll(strMatcher0, "VhJ#fCMwL*^==L");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}