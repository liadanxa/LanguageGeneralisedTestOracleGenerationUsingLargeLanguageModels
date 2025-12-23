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

public class FailingTests {

public void test9939()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("nPED");
      StrBuilder strBuilder1 = new StrBuilder("nPED");
      StrBuilder strBuilder2 = strBuilder0.replaceAll("", "nPED");
      StrBuilder strBuilder3 = strBuilder2.setNullText("nPED");
      StrBuilder strBuilder4 = new StrBuilder("org.apache.commons.lang.text.StrBuilder");
      StrBuilder strBuilder5 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#');
      String string0 = strBuilder2.rightString((-632));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder0, 1, '}');
    }

public void test8441()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vm.version");
      StrBuilder strBuilder1 = new StrBuilder();
      String string0 = strBuilder1.leftString((-924));
      StrBuilder strBuilder2 = strBuilder0.replaceAll("", "java.vm.version");
      StrBuilder strBuilder3 = strBuilder2.setNullText("java.vm.version");
      StrBuilder strBuilder4 = new StrBuilder((-5438));
      StrBuilder strBuilder5 = strBuilder0.appendFixedWidthPadRight((Object) strBuilder4, (-5438), '@');
      StrBuilder strBuilder6 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#');
      StrBuilder strBuilder7 = strBuilder2.append(strBuilder0, 1, 115);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight(1, 10, '/');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7602()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vm.version");
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = strBuilder0.replaceAll("", "java.vm.version");
      StrBuilder strBuilder3 = strBuilder2.setNullText("java.vm.version");
      StrBuilder strBuilder4 = new StrBuilder("org.apache.commons.lang.text.StrBuilder");
      StrBuilder strBuilder5 = new StrBuilder((-5438));
      StrBuilder strBuilder6 = strBuilder4.appendFixedWidthPadRight((Object) strBuilder5, (-5438), '@');
      StrBuilder strBuilder7 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#');
      StrBuilder strBuilder8 = strBuilder2.append(strBuilder0, 1, 115);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight(1, 10, '/');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7468()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = strBuilder0.replaceAll("", "java.vm.version");
      StrBuilder strBuilder3 = strBuilder2.setNullText("java.vm.version");
      StrBuilder strBuilder4 = new StrBuilder("org.apache.commons.lang.text.StrBuilder");
      StrBuilder strBuilder5 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder0, 1, '^');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12521()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "");
      StrBuilder strBuilder5 = strBuilder1.setNullText("");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrBuilder strBuilder6 = new StrBuilder(27);
      StrBuilder strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-');
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object0 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder4, 32, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12316()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder0.replaceAll("", "");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      StrBuilder strBuilder5 = new StrBuilder(27);
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-');
      Object object0 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder6.appendFixedWidthPadRight((Object) strMatcher0, 32, '*');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12226()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vendor.url");
      StrBuilder strBuilder1 = new StrBuilder("");
      StrBuilder strBuilder2 = strBuilder0.appendFixedWidthPadRight((-194), 27, '-');
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object1 = new Object();
      StrBuilder strBuilder4 = new StrBuilder(5);
      Object object2 = strBuilder_StrBuilderTokenizer0.clone();
      Object object3 = strBuilder_StrBuilderTokenizer0.clone();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight(object3, 1, '~');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11651()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-1514));
      StrBuilder strBuilder1 = new StrBuilder("");
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = (StrBuilder.StrBuilderTokenizer)strBuilder_StrBuilderTokenizer0.clone();
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object0 = new Object();
      StrBuilder strBuilder4 = new StrBuilder(48);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer2 = (StrBuilder.StrBuilderTokenizer)strBuilder_StrBuilderTokenizer1.clone();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight((Object) strBuilder_StrBuilderTokenizer2, 27, '~');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11531()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("", "");
      StrBuilder strBuilder5 = strBuilder1.setNullText("");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrBuilder strBuilder6 = new StrBuilder(27);
      StrBuilder strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-');
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object0 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder4, 32, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11505()  throws Throwable  {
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
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder5 = new StrBuilder(27);
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-');
      Object object0 = new Object();
      StrBuilder strBuilder7 = new StrBuilder(27);
      StrBuilder strBuilder8 = strBuilder5.deleteFirst("StrTokenizer");
      StrBuilder strBuilder9 = strBuilder8.trim();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder4, 5, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5038()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      char[] charArray0 = new char[4];
      charArray0[0] = '\\';
      charArray0[1] = 'g';
      charArray0[2] = '6';
      charArray0[3] = '\\';
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder5 = new StrBuilder(27);
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-');
      Object object0 = new Object();
      StrBuilder strBuilder7 = new StrBuilder(27);
      StrBuilder strBuilder8 = strBuilder5.deleteFirst("StrTokenizer");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder4, 5, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6140()  throws Throwable  {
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
      StrBuilder strBuilder6 = new StrBuilder(27);
      StrBuilder strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-');
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object0 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder4, 32, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11623()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-1514));
      StrBuilder strBuilder1 = new StrBuilder("");
      StrBuilder strBuilder2 = new StrBuilder(2662);
      StrBuilder strBuilder3 = strBuilder2.appendFixedWidthPadRight_original(strBuilder0, 27, 'O');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      strBuilder0.appendFixedWidthPadRight((Object) null, 82, 'O');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12434()  throws Throwable  {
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
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder2.appendFixedWidthPadRight((Object) strBuilder_StrBuilderTokenizer0, 27, 'H');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11342()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(5);
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((-3273), 33, '-');
      Object object0 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight((Object) "user.timezone", 5, 'B');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1841()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(2, 2, '\u001D');
      char[] charArray0 = new char[9];
      charArray0[0] = '\u001D';
      charArray0[1] = '\u001D';
      charArray0[2] = '\u001D';
      charArray0[3] = '\u001D';
      charArray0[4] = '\u001D';
      charArray0[5] = '\u001D';
      charArray0[6] = '\u001D';
      charArray0[7] = '\u001D';
      charArray0[8] = '\u001D';
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder2 = new StrBuilder(0);
      StrBuilder strBuilder3 = strBuilder1.appendFixedWidthPadRight(0, 28, '\u001D');
      boolean boolean0 = strBuilder2.contains("`fC+Dq`vUc2B`!%wS");
      Object object0 = new Object();
      StrBuilder strBuilder4 = new StrBuilder(0);
      StrBuilder strBuilder5 = strBuilder1.deleteFirst("*@:+S/_t^");
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      strBuilder3.appendFixedWidthPadRight((Object) null, 57, 'I');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1723()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(10);
      StrBuilder strBuilder1 = new StrBuilder(10);
      StrBuilder strBuilder2 = strBuilder0.append((long) 10);
      StrBuilder strBuilder3 = strBuilder1.trim();
      char[] charArray0 = new char[3];
      charArray0[0] = '=';
      charArray0[1] = '=';
      charArray0[2] = '\\';
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder4 = new StrBuilder(27);
      StrBuilder strBuilder5 = strBuilder4.appendFixedWidthPadRight((-1796), (-1796), ';');
      boolean boolean0 = strBuilder5.contains("*@:+S/_t^");
      Object object0 = new Object();
      StrBuilder strBuilder6 = new StrBuilder((-1796));
      StrBuilder strBuilder7 = strBuilder5.deleteFirst("*@:+S/_t^");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder5.appendFixedWidthPadRight((Object) strBuilder6, 10, '<');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1017()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(10);
      StrBuilder strBuilder1 = new StrBuilder(10);
      StrBuilder strBuilder2 = strBuilder0.append((long) 10);
      StrBuilder strBuilder3 = strBuilder1.trim();
      StrBuilder strBuilder4 = strBuilder3.appendNull();
      StrBuilder strBuilder5 = strBuilder4.append((long) 10);
      StrBuilder strBuilder6 = strBuilder5.trim();
      StrBuilder strBuilder7 = strBuilder2.append('2');
      String string0 = strBuilder5.toString();
      StrBuilder strBuilder8 = strBuilder1.deleteFirst("org.apache.commons.lang.text.StrMatcher");
      boolean boolean0 = strBuilder4.contains("org.apache.commons.lang.text.StrMatcher");
      Object object0 = new Object();
      StrBuilder strBuilder9 = new StrBuilder("9)M>]&`");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder9, 34, 'C');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15924()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vendor.url");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('I');
      char[] charArray0 = new char[7];
      charArray0[0] = 'I';
      charArray0[1] = 'I';
      charArray0[2] = 'I';
      charArray0[3] = 'I';
      charArray0[4] = 'I';
      charArray0[5] = 'I';
      StrBuilder strBuilder2 = strBuilder1.append(charArray0, 3, 3);
      strBuilder1.size = 1;
      StrBuilder strBuilder3 = new StrBuilder("");
      StrBuilder strBuilder4 = new StrBuilder(1);
      StrBuilder strBuilder5 = strBuilder4.deleteAll("DMG*<uGh)jmI");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object0 = new Object();
      Object object1 = strBuilder_StrBuilderTokenizer0.clone();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight(object1, 3, 'y');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15905()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder1.new StrBuilderTokenizer();
      Object object0 = new Object();
      StrBuilder strBuilder3 = new StrBuilder();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.appendFixedWidthPadRight((Object) strBuilder_StrBuilderTokenizer1, 50, '`');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15620()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vendor.url");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('I');
      strBuilder1.size = (int) 'I';
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      Object object1 = new Object();
      StrBuilder strBuilder4 = new StrBuilder(528);
      StrBuilder strBuilder5 = strBuilder4.appendFixedWidthPadRight(object0, 15, 'I');
      int int0 = strBuilder2.length();
      Object object2 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.appendFixedWidthPadRight((Object) strBuilder2, 391, 'I');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15613()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vendor.url");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('I');
      char[] charArray0 = new char[6];
      charArray0[0] = 'I';
      charArray0[1] = 'I';
      charArray0[2] = 'I';
      charArray0[3] = 'I';
      charArray0[4] = 'I';
      charArray0[5] = 'I';
      StrBuilder strBuilder2 = strBuilder1.append(charArray0, 3, 3);
      strBuilder1.size = 1;
      StrBuilder strBuilder3 = new StrBuilder("");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder4.new StrBuilderTokenizer();
      StrBuilder strBuilder5 = strBuilder0.appendFixedWidthPadRight(88, 1, 'e');
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder4.appendFixedWidthPadRight(object0, 3, '8');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15532()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      Object object0 = new Object();
      StrBuilder strBuilder1 = new StrBuilder(47);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight((Object) strBuilder1, 47, 'w');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15485()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((-2958), (-2958), '^');
      StrBuilder strBuilder2 = strBuilder0.appendFixedWidthPadRight((-729), 20, '^');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      Object object1 = new Object();
      StrBuilder strBuilder3 = new StrBuilder(9);
      StrBuilder strBuilder4 = new StrBuilder("Invalid length: ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder2.appendFixedWidthPadRight((Object) strBuilder4, 20, 'G');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15374()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vendor.url");
      StrBuilder strBuilder1 = new StrBuilder("Ru/");
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrBuilder strBuilder3 = strBuilder2.appendFixedWidthPadRight(2377, 4, '>');
      Object object0 = new Object();
      StrBuilder strBuilder4 = new StrBuilder("Ru/");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder4.appendFixedWidthPadRight((Object) strBuilder3, 4, '>');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15331()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vendor.url");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('I');
      char[] charArray0 = new char[6];
      charArray0[0] = 'I';
      charArray0[1] = 'I';
      charArray0[2] = 'I';
      charArray0[3] = 'I';
      charArray0[4] = 'I';
      charArray0[5] = 'I';
      StrBuilder strBuilder2 = strBuilder1.append(charArray0, 3, 3);
      strBuilder1.size = 1;
      StrBuilder strBuilder3 = new StrBuilder("");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder4.new StrBuilderTokenizer();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = (StrBuilder.StrBuilderTokenizer)strBuilder_StrBuilderTokenizer0.clone();
      Object object0 = new Object();
      char[] charArray1 = new char[7];
      charArray1[0] = 'I';
      charArray1[1] = 'I';
      charArray1[2] = 'I';
      charArray1[3] = 'I';
      charArray1[4] = 'I';
      charArray1[5] = 'I';
      charArray1[6] = ' ';
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer2 = (StrBuilder.StrBuilderTokenizer)strBuilder_StrBuilderTokenizer1.clone();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder4.appendFixedWidthPadRight((Object) strBuilder_StrBuilderTokenizer2, 1, 'I');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15120()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vendor.url");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('I');
      char[] charArray0 = new char[6];
      charArray0[0] = 'I';
      charArray0[1] = 'I';
      charArray0[2] = 'I';
      charArray0[3] = 'I';
      charArray0[4] = 'I';
      charArray0[5] = 'I';
      StrBuilder strBuilder2 = strBuilder1.append(charArray0, 3, 3);
      strBuilder1.size = 1;
      StrBuilder strBuilder3 = new StrBuilder("");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder4.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      Object object1 = new Object();
      char[] charArray1 = new char[7];
      charArray1[0] = 'I';
      charArray1[1] = 'I';
      charArray1[2] = 'I';
      charArray1[3] = 'I';
      StrBuilder strBuilder5 = new StrBuilder("");
      StrBuilder strBuilder6 = strBuilder4.appendFixedWidthPadRight((Object) strBuilder5, (-416), 'I');
      int int0 = strBuilder6.length();
      Object object2 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder2.appendFixedWidthPadRight((Object) strBuilder_StrBuilderTokenizer0, 15, 'I');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15107()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vendor.url");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('I');
      strBuilder1.size = (int) 'I';
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      Object object1 = new Object();
      StrBuilder strBuilder4 = new StrBuilder(528);
      StrBuilder strBuilder5 = strBuilder4.appendFixedWidthPadRight(object0, 15, 'I');
      int int0 = strBuilder2.length();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.appendFixedWidthPadRight((Object) strBuilder2, 391, 'I');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14904()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vendor.url");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('I');
      char[] charArray0 = new char[6];
      charArray0[0] = 'I';
      charArray0[1] = 'I';
      charArray0[2] = 'I';
      charArray0[3] = 'I';
      charArray0[4] = 'I';
      charArray0[5] = 'I';
      StrBuilder strBuilder2 = strBuilder1.append(charArray0, 3, 3);
      StrBuilder strBuilder3 = strBuilder2.appendFixedWidthPadLeft((Object) strBuilder0, 3, 'I');
      strBuilder1.size = 1;
      StrBuilder strBuilder4 = new StrBuilder("");
      StrBuilder strBuilder5 = new StrBuilder(1);
      StrBuilder strBuilder6 = strBuilder5.deleteAll("DMG*<uGhg)jmI>");
      StrBuilder strBuilder7 = strBuilder6.deleteFirst((StrMatcher) null);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object0 = new Object();
      Object object1 = strBuilder_StrBuilderTokenizer0.clone();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder4.appendFixedWidthPadRight(object1, 3, 'y');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14898()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vendor.url");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('I');
      char[] charArray0 = new char[6];
      charArray0[0] = 'I';
      charArray0[1] = 'I';
      charArray0[2] = 'I';
      charArray0[3] = 'I';
      charArray0[4] = 'I';
      charArray0[5] = 'I';
      StrBuilder strBuilder2 = strBuilder1.append(charArray0, 3, 3);
      strBuilder1.size = 1;
      StrBuilder strBuilder3 = new StrBuilder("");
      StrBuilder strBuilder4 = new StrBuilder(1);
      StrBuilder strBuilder5 = strBuilder4.deleteAll("DMG*<uGh)jmI");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object0 = new Object();
      Object object1 = strBuilder_StrBuilderTokenizer0.clone();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight(object1, 3, 'y');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14582()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vendor.url");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('I');
      char[] charArray0 = new char[6];
      charArray0[0] = 'I';
      charArray0[1] = 'I';
      charArray0[2] = 'I';
      charArray0[3] = 'I';
      charArray0[4] = 'I';
      charArray0[5] = 'I';
      StrBuilder strBuilder2 = strBuilder1.append(charArray0, 3, 3);
      strBuilder1.size = 1;
      StrBuilder strBuilder3 = new StrBuilder("");
      StrBuilder strBuilder4 = new StrBuilder(1);
      StrBuilder strBuilder5 = strBuilder4.deleteAll("DMG*<uGhg)jmI>");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object0 = new Object();
      Object object1 = strBuilder_StrBuilderTokenizer0.clone();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight(object1, 3, 'y');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15880()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-D[");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u000B', (int) '\u000B', '\u000B');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      char[] charArray0 = new char[15];
      charArray0[0] = '\\';
      charArray0[1] = 'g';
      charArray0[2] = '6';
      charArray0[3] = '\\';
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder5 = new StrBuilder(27);
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-');
      Object object0 = new Object();
      StrBuilder strBuilder7 = new StrBuilder();
      StrBuilder strBuilder8 = strBuilder5.deleteFirst("StrTokenizer");
      StrBuilder strBuilder9 = strBuilder8.trim();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder4, 5, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15661()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-1514));
      StrBuilder strBuilder1 = new StrBuilder("");
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder3.new StrBuilderTokenizer();
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      StrBuilder strBuilder4 = strBuilder2.append((-1507.9F));
      StrBuilder strBuilder5 = new StrBuilder(48);
      StrBuilder strBuilder6 = new StrBuilder(2424);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder2.appendFixedWidthPadRight(15, 15, '\u0018');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14655()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(27, 27, '-');
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object0 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight((Object) strBuilder0, 32, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15814()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(5);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight((Object) "user.timezone", 5, 'B');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test895()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      char[] charArray0 = new char[4];
      charArray0[0] = '\\';
      charArray0[1] = '\\';
      charArray0[2] = '6';
      charArray0[3] = '\\';
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder5 = new StrBuilder(3648);
      StrBuilder strBuilder6 = strBuilder4.appendFixedWidthPadRight(3648, 39, 'X');
      Object object0 = new Object();
      StrBuilder strBuilder7 = new StrBuilder(3648);
      StrBuilder strBuilder8 = new StrBuilder(39);
      StrBuilder strBuilder9 = strBuilder8.deleteFirst("org.apache.commons.lang.SystemUtils");
      StrBuilder strBuilder10 = strBuilder6.trim();
      StrBuilder strBuilder11 = new StrBuilder("org.apache.commons.lang.SystemUtils");
      StrBuilder strBuilder12 = new StrBuilder("org.apache.commons.lang.SystemUtils");
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      strBuilder12.appendFixedWidthPadRight((Object) null, 39, ';');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30()  throws Throwable  {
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
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder5 = new StrBuilder(27);
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-');
      Object object0 = new Object();
      StrBuilder strBuilder7 = new StrBuilder(27);
      StrBuilder strBuilder8 = strBuilder5.deleteFirst("StrTokenizer");
      StrBuilder strBuilder9 = strBuilder8.trim();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder4, 5, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "");
      StrBuilder strBuilder5 = strBuilder1.setNullText("");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrBuilder strBuilder6 = new StrBuilder(27);
      StrBuilder strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-');
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object0 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder4, 32, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vm.version");
      StrBuilder strBuilder1 = new StrBuilder();
      String string0 = strBuilder1.leftString((-924));
      StrBuilder strBuilder2 = strBuilder0.replaceAll("", "java.vm.version");
      StrBuilder strBuilder3 = strBuilder2.setNullText("java.vm.version");
      StrBuilder strBuilder4 = new StrBuilder((-5438));
      StrBuilder strBuilder5 = strBuilder0.appendFixedWidthPadRight((Object) strBuilder4, (-5438), '@');
      StrBuilder strBuilder6 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#');
      StrBuilder strBuilder7 = strBuilder2.append(strBuilder0, 1, 115);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight(1, 10, '/');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("nPED");
      StrBuilder strBuilder1 = new StrBuilder("nPED");
      StrBuilder strBuilder2 = strBuilder0.replaceAll("", "nPED");
      StrBuilder strBuilder3 = strBuilder2.setNullText("nPED");
      StrBuilder strBuilder4 = new StrBuilder("org.apache.commons.lang.text.StrBuilder");
      StrBuilder strBuilder5 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#');
      String string0 = strBuilder2.rightString((-632));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder0, 1, '}');
    }

public void test59521()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(5);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      StrBuilder strBuilder1 = new StrBuilder(1735);
      StrBuilder strBuilder2 = strBuilder1.appendFixedWidthPadRight_original(strBuilder0, (-1172), '_');
      StrBuilder strBuilder3 = new StrBuilder(9);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight((Object) strBuilder3, 39, '3');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test59490()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(5);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight((Object) "user.timezone", 5, 'B');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test59454()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.append((-1139.0F));
      Object object0 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight(object0, 1, 'c');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test59380()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = new StrBuilder();
      String string0 = strBuilder1.leftString((-924));
      StrBuilder strBuilder2 = strBuilder0.replaceAll("", "java.vm.version");
      StrBuilder strBuilder3 = strBuilder2.setNullText("java.vm.version");
      StrBuilder strBuilder4 = new StrBuilder((-5438));
      StrBuilder strBuilder5 = strBuilder0.appendFixedWidthPadRight((Object) strBuilder4, (-5438), '@');
      StrBuilder strBuilder6 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#');
      StrBuilder strBuilder7 = new StrBuilder();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight(1, 10, '/');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test59377()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(10);
      StrBuilder strBuilder1 = new StrBuilder(10);
      StrBuilder strBuilder2 = strBuilder0.append((long) 10);
      StrBuilder strBuilder3 = strBuilder1.trim();
      char[] charArray0 = new char[3];
      charArray0[0] = '=';
      charArray0[1] = '=';
      charArray0[2] = '\\';
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder4 = new StrBuilder(27);
      StrBuilder strBuilder5 = strBuilder4.appendPadding(48, '=');
      StrBuilder strBuilder6 = strBuilder4.appendFixedWidthPadRight((-1796), (-1796), ';');
      boolean boolean0 = strBuilder6.contains("*@:+S/_t^");
      Object object0 = new Object();
      StrBuilder strBuilder7 = new StrBuilder((-1796));
      StrBuilder strBuilder8 = strBuilder7.append("(S_,C:");
      StrBuilder strBuilder9 = strBuilder6.deleteFirst("*@:+S/_t^");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder6.appendFixedWidthPadRight((Object) strBuilder7, 10, '<');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test59355()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(5);
      StrBuilder strBuilder1 = new StrBuilder((String) null);
      StrBuilder strBuilder2 = new StrBuilder(658);
      StrBuilder strBuilder3 = strBuilder2.appendFixedWidthPadRight_original(strBuilder1, 2802, '\\');
      StrBuilder strBuilder4 = new StrBuilder(658);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder2.appendFixedWidthPadRight((Object) strBuilder4, 6, 'f');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test59134()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = new StrBuilder((-4484));
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.cloneReset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight(object0, 10, '^');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test58984()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.cloneReset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight(object0, 4, '@');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test58777()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      StrBuilder strBuilder1 = new StrBuilder();
      Object object0 = strBuilder_StrBuilderTokenizer0.cloneReset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.appendFixedWidthPadRight(object0, 13, 'u');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test58691()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder0.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight_original(object0, (-1), ',');
      StrBuilder strBuilder2 = new StrBuilder();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.appendFixedWidthPadRight((Object) strBuilder2, 48, 'M');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test51()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(10);
      StrBuilder strBuilder1 = new StrBuilder(10);
      StrBuilder strBuilder2 = strBuilder0.append((long) 10);
      StrBuilder strBuilder3 = strBuilder1.trim();
      char[] charArray0 = new char[3];
      charArray0[0] = '=';
      charArray0[1] = '=';
      charArray0[2] = '\\';
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder4 = new StrBuilder(27);
      StrBuilder strBuilder5 = strBuilder4.appendFixedWidthPadRight((-1796), (-1796), ';');
      boolean boolean0 = strBuilder5.contains("*@:+S/_t^");
      Object object0 = new Object();
      StrBuilder strBuilder6 = new StrBuilder((-1796));
      StrBuilder strBuilder7 = strBuilder5.deleteFirst("*@:+S/_t^");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder5.appendFixedWidthPadRight((Object) strBuilder6, 10, '<');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6_dup1()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vm.version");
      StrBuilder strBuilder1 = new StrBuilder();
      String string0 = strBuilder1.leftString((-924));
      StrBuilder strBuilder2 = strBuilder0.replaceAll("", "java.vm.version");
      StrBuilder strBuilder3 = strBuilder2.setNullText("java.vm.version");
      StrBuilder strBuilder4 = new StrBuilder((-5438));
      StrBuilder strBuilder5 = strBuilder0.appendFixedWidthPadRight((Object) strBuilder4, (-5438), '@');
      StrBuilder strBuilder6 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#');
      StrBuilder strBuilder7 = strBuilder2.append(strBuilder0, 1, 115);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight(1, 10, '/');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup1()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("nPED");
      StrBuilder strBuilder1 = new StrBuilder("nPED");
      StrBuilder strBuilder2 = strBuilder0.replaceAll("", "nPED");
      StrBuilder strBuilder3 = strBuilder2.setNullText("nPED");
      StrBuilder strBuilder4 = new StrBuilder("org.apache.commons.lang.text.StrBuilder");
      StrBuilder strBuilder5 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#');
      String string0 = strBuilder2.rightString((-632));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder0, 1, '}');
    }

public void test1525()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-D[");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u000B', (int) '\u000B', '\u000B');
      StrBuilder strBuilder2 = strBuilder1.deleteFirst('!');
      StrBuilder strBuilder3 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder strBuilder5 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder4.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrMatcher strMatcher1 = StrMatcher.stringMatcher("8oe8v");
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      char[] charArray0 = new char[4];
      charArray0[1] = 'g';
      charArray0[2] = '6';
      charArray0[3] = '\\';
      StrMatcher strMatcher2 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder6 = new StrBuilder(27);
      StrBuilder strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-');
      Object object0 = new Object();
      StrBuilder strBuilder8 = new StrBuilder(27);
      StrBuilder strBuilder9 = strBuilder6.deleteFirst("StrTokenizer");
      StrBuilder strBuilder10 = strBuilder9.trim();
      StrBuilder strBuilder11 = strBuilder5.deleteFirst('g');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder4.appendFixedWidthPadRight((Object) strBuilder5, 5, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2435()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "");
      StrBuilder strBuilder5 = strBuilder1.setNullText("");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrBuilder strBuilder6 = new StrBuilder(27);
      StrBuilder strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-');
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object0 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder4, 32, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1076()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteChar('_');
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer1 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      char[] charArray0 = new char[4];
      charArray0[0] = '\\';
      charArray0[1] = 'g';
      charArray0[2] = '6';
      charArray0[3] = '\\';
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder5 = new StrBuilder(27);
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-');
      Object object0 = new Object();
      StrBuilder strBuilder7 = new StrBuilder(27);
      StrBuilder strBuilder8 = strBuilder5.deleteFirst("StrTokenizer");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder4, 5, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder0.replaceAll("", "");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      StrBuilder strBuilder5 = new StrBuilder(27);
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-');
      Object object0 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder6.appendFixedWidthPadRight((Object) strMatcher0, 32, '*');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test423()  throws Throwable  {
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
      StrBuilder strBuilder6 = new StrBuilder(27);
      StrBuilder strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-');
      Object object0 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder4, 32, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36()  throws Throwable  {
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
      StrBuilder strBuilder6 = new StrBuilder(27);
      StrBuilder strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-');
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object0 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder4, 32, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test27()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("", "");
      StrBuilder strBuilder5 = strBuilder1.setNullText("");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrBuilder strBuilder6 = new StrBuilder(27);
      StrBuilder strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-');
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object0 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder4, 32, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test45()  throws Throwable  {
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
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder2.appendFixedWidthPadRight((Object) strBuilder_StrBuilderTokenizer0, 27, 'H');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2497()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-1514));
      StrBuilder strBuilder1 = new StrBuilder("");
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = strBuilder2.ensureCapacity(1646);
      StrBuilder strBuilder4 = strBuilder0.appendFixedWidthPadRight(48, 27, '-');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = (StrBuilder.StrBuilderTokenizer)strBuilder_StrBuilderTokenizer0.clone();
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object0 = new Object();
      StrBuilder strBuilder5 = new StrBuilder(48);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer2 = (StrBuilder.StrBuilderTokenizer)strBuilder_StrBuilderTokenizer1.clone();
      StrBuilder strBuilder6 = strBuilder1.appendFixedWidthPadRight_original(strBuilder_StrBuilderTokenizer1, 406, '`');
      StrBuilder strBuilder7 = new StrBuilder("%hv69W1][oS$Ix");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.appendFixedWidthPadRight(22, 22, '');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2529()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("~");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder1.setNullText("~");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrBuilder strBuilder4 = strBuilder1.appendFixedWidthPadRight(27, 27, '-');
      StrBuilder strBuilder5 = new StrBuilder(27);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.appendFixedWidthPadRight((Object) strBuilder0, 29, 'y');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2268()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(5);
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((-3273), 33, '-');
      Object object0 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight((Object) "user.timezone", 5, 'B');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2161()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = strBuilder0.replaceAll("", "java.vm.version");
      StrBuilder strBuilder3 = new StrBuilder("org.apache.commons.lang.text.StrBuilder");
      StrBuilder strBuilder4 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.appendFixedWidthPadRight((Object) strBuilder0, 1, '^');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test145()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-D[");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u000B', (int) '\u000B', '\u000B');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      char[] charArray0 = new char[4];
      charArray0[0] = '\\';
      charArray0[1] = 'g';
      charArray0[2] = 'g';
      charArray0[3] = '\\';
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder5 = new StrBuilder(27);
      StrBuilder strBuilder6 = strBuilder2.appendFixedWidthPadRight(32, 10003, '');
      StrBuilder strBuilder7 = strBuilder5.append(32);
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object0 = new Object();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      strBuilder5.appendFixedWidthPadRight((Object) null, 32, '\\');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test51_dup1()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(10);
      StrBuilder strBuilder1 = new StrBuilder(10);
      StrBuilder strBuilder2 = strBuilder0.append((long) 10);
      StrBuilder strBuilder3 = strBuilder1.trim();
      char[] charArray0 = new char[3];
      charArray0[0] = '=';
      charArray0[1] = '=';
      charArray0[2] = '\\';
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder4 = new StrBuilder(27);
      StrBuilder strBuilder5 = strBuilder4.appendFixedWidthPadRight((-1796), (-1796), ';');
      boolean boolean0 = strBuilder5.contains("*@:+S/_t^");
      Object object0 = new Object();
      StrBuilder strBuilder6 = new StrBuilder((-1796));
      StrBuilder strBuilder7 = strBuilder5.deleteFirst("*@:+S/_t^");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder5.appendFixedWidthPadRight((Object) strBuilder6, 10, '<');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30_dup1()  throws Throwable  {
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
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder5 = new StrBuilder(27);
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-');
      Object object0 = new Object();
      StrBuilder strBuilder7 = new StrBuilder(27);
      StrBuilder strBuilder8 = strBuilder5.deleteFirst("StrTokenizer");
      StrBuilder strBuilder9 = strBuilder8.trim();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder4, 5, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6_dup2()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vm.version");
      StrBuilder strBuilder1 = new StrBuilder();
      String string0 = strBuilder1.leftString((-924));
      StrBuilder strBuilder2 = strBuilder0.replaceAll("", "java.vm.version");
      StrBuilder strBuilder3 = strBuilder2.setNullText("java.vm.version");
      StrBuilder strBuilder4 = new StrBuilder((-5438));
      StrBuilder strBuilder5 = strBuilder0.appendFixedWidthPadRight((Object) strBuilder4, (-5438), '@');
      StrBuilder strBuilder6 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#');
      StrBuilder strBuilder7 = strBuilder2.append(strBuilder0, 1, 115);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight(1, 10, '/');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup2()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("nPED");
      StrBuilder strBuilder1 = new StrBuilder("nPED");
      StrBuilder strBuilder2 = strBuilder0.replaceAll("", "nPED");
      StrBuilder strBuilder3 = strBuilder2.setNullText("nPED");
      StrBuilder strBuilder4 = new StrBuilder("org.apache.commons.lang.text.StrBuilder");
      StrBuilder strBuilder5 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#');
      String string0 = strBuilder2.rightString((-632));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder0, 1, '}');
    }

public void test2690()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = strBuilder0.replaceAll("7>G", "('(,LxG(u");
      StrBuilder strBuilder2 = strBuilder1.setNullText("7>G");
      StrBuilder strBuilder3 = strBuilder2.append(0.0F);
      StrTokenizer strTokenizer0 = strBuilder3.asTokenizer();
      StrBuilder strBuilder4 = new StrBuilder("O!rEBMy?8+V2Z'P");
      StrBuilder strBuilder5 = strBuilder0.appendFixedWidthPadRight_original("7>G", 1200, 'u');
      StrBuilder strBuilder6 = strBuilder5.appendNewLine();
      String string0 = strBuilder5.rightString(1212);
      StrBuilder strBuilder7 = new StrBuilder();
      char[] charArray0 = strBuilder3.toCharArray();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder7.appendFixedWidthPadRight((Object) strBuilder5, 40, 'u');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2400()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(10);
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(115, 115, 'u');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("0g#dUz", "0g#dUz");
      StrBuilder strBuilder3 = strBuilder0.setNullText("tG:\"@tQc");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      StrBuilder strBuilder4 = strBuilder0.appendFixedWidthPadRight(115, (int) 'u', 'u');
      StrBuilder strBuilder5 = new StrBuilder(117);
      Object object0 = strBuilder_StrBuilderTokenizer0.cloneReset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder2.appendFixedWidthPadRight(object0, 14, 'u');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1679()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("nPED");
      StrBuilder strBuilder1 = new StrBuilder("nPED");
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder2.setNullText("nPED");
      StrBuilder strBuilder4 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#');
      String string0 = strBuilder2.rightString((-632));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight(2495, 22, '&');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vm.version");
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = strBuilder0.replaceAll("", "java.vm.version");
      StrBuilder strBuilder3 = strBuilder2.setNullText("java.vm.version");
      StrBuilder strBuilder4 = new StrBuilder("org.apache.commons.lang.text.StrBuilder");
      StrBuilder strBuilder5 = new StrBuilder((-5438));
      StrBuilder strBuilder6 = strBuilder4.appendFixedWidthPadRight((Object) strBuilder5, (-5438), '@');
      StrBuilder strBuilder7 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#');
      StrBuilder strBuilder8 = strBuilder2.append(strBuilder0, 1, 115);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight(1, 10, '/');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3164()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-D[");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u000B', (int) '\u000B', '\u000B');
      StrBuilder strBuilder2 = strBuilder1.append(true);
      StrBuilder strBuilder3 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder4 = new StrBuilder();
      StrBuilder strBuilder5 = strBuilder4.deleteFirst('2');
      StrBuilder strBuilder6 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder4.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      char[] charArray0 = new char[4];
      charArray0[0] = '\\';
      charArray0[1] = 'g';
      charArray0[2] = '6';
      charArray0[3] = '\\';
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder7 = new StrBuilder(27);
      StrBuilder strBuilder8 = strBuilder7.appendFixedWidthPadRight(27, 27, '-');
      Object object0 = new Object();
      StrBuilder strBuilder9 = new StrBuilder(27);
      StrBuilder strBuilder10 = strBuilder7.deleteFirst("StrTokenizer");
      StrBuilder strBuilder11 = strBuilder4.replaceAll("", "");
      StrBuilder strBuilder12 = strBuilder10.trim();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder4.appendFixedWidthPadRight((Object) strBuilder6, 5, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test952()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vendor.url");
      StrBuilder strBuilder1 = new StrBuilder("");
      StrBuilder strBuilder2 = strBuilder0.appendFixedWidthPadRight((-194), 27, '-');
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object1 = new Object();
      StrBuilder strBuilder4 = new StrBuilder(5);
      Object object2 = strBuilder_StrBuilderTokenizer0.clone();
      Object object3 = strBuilder_StrBuilderTokenizer0.clone();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight(object3, 1, '~');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test341()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vendor.url");
      StrBuilder strBuilder1 = new StrBuilder("");
      StrBuilder strBuilder2 = strBuilder0.appendFixedWidthPadRight((-194), 27, '-');
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder3.new StrBuilderTokenizer();
      boolean boolean0 = strBuilder_StrBuilderTokenizer1.isEmptyTokenAsNull();
      Object object0 = new Object();
      StrBuilder strBuilder4 = new StrBuilder(5);
      Object object1 = strBuilder_StrBuilderTokenizer0.clone();
      Object object2 = strBuilder_StrBuilderTokenizer0.clone();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight(object2, 1, '~');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test45_dup1()  throws Throwable  {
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
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder2.appendFixedWidthPadRight((Object) strBuilder_StrBuilderTokenizer0, 27, 'H');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2013()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-1514));
      StrBuilder strBuilder1 = new StrBuilder("");
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-');
      Object object0 = new Object();
      StrBuilder strBuilder4 = new StrBuilder(9997);
      StrBuilder strBuilder5 = strBuilder3.replaceAll("", "");
      StrBuilder strBuilder6 = strBuilder2.setNullText("java.awt.headless");
      StrBuilder strBuilder7 = new StrBuilder("");
      StrBuilder strBuilder8 = new StrBuilder();
      StrBuilder strBuilder9 = strBuilder6.appendFixedWidthPadRight_original(strBuilder8, 9997, 'F');
      StrBuilder strBuilder10 = new StrBuilder("java.awt.headless");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder8.appendFixedWidthPadRight((Object) strBuilder10, 4, 'F');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test566()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vendor.url");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('I');
      strBuilder1.size = (int) 'I';
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      String[] stringArray0 = strBuilder_StrBuilderTokenizer0.getTokenArray();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      Object object1 = new Object();
      StrBuilder strBuilder4 = new StrBuilder(528);
      StrBuilder strBuilder5 = strBuilder4.appendFixedWidthPadRight(object0, 15, 'I');
      int int0 = strBuilder2.length();
      Object object2 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.appendFixedWidthPadRight((Object) strBuilder2, 391, 'I');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test60()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vendor.url");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('I');
      strBuilder1.size = (int) 'I';
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      Object object1 = new Object();
      StrBuilder strBuilder4 = new StrBuilder(528);
      StrBuilder strBuilder5 = strBuilder4.appendFixedWidthPadRight(object0, 15, 'I');
      int int0 = strBuilder2.length();
      Object object2 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.appendFixedWidthPadRight((Object) strBuilder2, 391, 'I');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test63()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vendor.url");
      StrBuilder strBuilder1 = strBuilder0.deleteFirst('I');
      strBuilder1.size = (int) 'I';
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      Object object1 = new Object();
      StrBuilder strBuilder4 = new StrBuilder(528);
      StrBuilder strBuilder5 = strBuilder4.appendFixedWidthPadRight(object0, 15, 'I');
      int int0 = strBuilder2.length();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder1.appendFixedWidthPadRight((Object) strBuilder2, 391, 'I');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test587()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder1.setNullText("");
      StrBuilder strBuilder5 = new StrBuilder(27);
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-');
      Object object0 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder3, 32, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1820()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(5);
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((-3273), 33, '-');
      Object object0 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight((Object) "user.timezone", 5, 'B');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3375()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      Object object0 = new Object();
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight(object0, 108, 'Y');
      StrBuilder strBuilder2 = strBuilder1.append("[Defects4J_BugReport_Violami=n]", 9, 9);
      StrBuilder strBuilder3 = strBuilder0.setNewLineText("Windows 9");
      StrBuilder strBuilder4 = strBuilder3.append(9);
      StrMatcher.CharMatcher strMatcher_CharMatcher0 = new StrMatcher.CharMatcher('Y');
      boolean boolean0 = strBuilder4.contains((StrMatcher) strMatcher_CharMatcher0);
      StrBuilder strBuilder5 = strBuilder0.append(strBuilder2, 9, 9);
      StrBuilder strBuilder6 = strBuilder5.deleteAll('Q');
      boolean boolean1 = strBuilder2.contains('\'');
      String string0 = strBuilder0.getNewLineText();
      StrBuilder strBuilder7 = strBuilder0.append((Object) strBuilder2);
      Object object1 = new Object();
      StrBuilder strBuilder8 = strBuilder1.appendFixedWidthPadRight((Object) strBuilder7, 108, '\'');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder2.appendFixedWidthPadRight((Object) strBuilder4, 1, 'X');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2578()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder();
      StrBuilder strBuilder1 = new StrBuilder();
      StrBuilder strBuilder2 = strBuilder0.replaceAll("", "java.vm.version");
      StrBuilder strBuilder3 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight((Object) strBuilder0, 1, '^');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test638()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(5);
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((-3273), 33, '-');
      StrBuilder strBuilder2 = strBuilder0.trim();
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher((String) null);
      StrBuilder strBuilder3 = strBuilder2.deleteAll(strMatcher0);
      StrBuilder.StrBuilderReader strBuilder_StrBuilderReader0 = strBuilder1.new StrBuilderReader();
      strBuilder_StrBuilderReader0.mark(0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight(20, 6, '+');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test51_dup2()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder(10);
      StrBuilder strBuilder1 = new StrBuilder(10);
      StrBuilder strBuilder2 = strBuilder0.append((long) 10);
      StrBuilder strBuilder3 = strBuilder1.trim();
      char[] charArray0 = new char[3];
      charArray0[0] = '=';
      charArray0[1] = '=';
      charArray0[2] = '\\';
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder4 = new StrBuilder(27);
      StrBuilder strBuilder5 = strBuilder4.appendFixedWidthPadRight((-1796), (-1796), ';');
      boolean boolean0 = strBuilder5.contains("*@:+S/_t^");
      Object object0 = new Object();
      StrBuilder strBuilder6 = new StrBuilder((-1796));
      StrBuilder strBuilder7 = strBuilder5.deleteFirst("*@:+S/_t^");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder5.appendFixedWidthPadRight((Object) strBuilder6, 10, '<');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30_dup2()  throws Throwable  {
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
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder5 = new StrBuilder(27);
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-');
      Object object0 = new Object();
      StrBuilder strBuilder7 = new StrBuilder(27);
      StrBuilder strBuilder8 = strBuilder5.deleteFirst("StrTokenizer");
      StrBuilder strBuilder9 = strBuilder8.trim();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder4, 5, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15_dup1()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "");
      StrBuilder strBuilder5 = strBuilder1.setNullText("");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrBuilder strBuilder6 = new StrBuilder(27);
      StrBuilder strBuilder7 = strBuilder6.appendFixedWidthPadRight(27, 27, '-');
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object0 = new Object();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder4, 32, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6_dup3()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("java.vm.version");
      StrBuilder strBuilder1 = new StrBuilder();
      String string0 = strBuilder1.leftString((-924));
      StrBuilder strBuilder2 = strBuilder0.replaceAll("", "java.vm.version");
      StrBuilder strBuilder3 = strBuilder2.setNullText("java.vm.version");
      StrBuilder strBuilder4 = new StrBuilder((-5438));
      StrBuilder strBuilder5 = strBuilder0.appendFixedWidthPadRight((Object) strBuilder4, (-5438), '@');
      StrBuilder strBuilder6 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#');
      StrBuilder strBuilder7 = strBuilder2.append(strBuilder0, 1, 115);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight(1, 10, '/');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup3()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("nPED");
      StrBuilder strBuilder1 = new StrBuilder("nPED");
      StrBuilder strBuilder2 = strBuilder0.replaceAll("", "nPED");
      StrBuilder strBuilder3 = strBuilder2.setNullText("nPED");
      StrBuilder strBuilder4 = new StrBuilder("org.apache.commons.lang.text.StrBuilder");
      StrBuilder strBuilder5 = strBuilder0.appendFixedWidthPadRight_original("", 115, '#');
      String string0 = strBuilder2.rightString((-632));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder0, 1, '}');
    }

public void test1729()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-D[");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u000B', (int) '\u000B', '\u000B');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrMatcher strMatcher0 = strBuilder_StrBuilderTokenizer0.getTrimmerMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher0);
      StrBuilder strBuilder4 = strBuilder0.appendFixedWidthPadRight(51, 51, 'H');
      StrBuilder strBuilder5 = new StrBuilder(957);
      Object object0 = strBuilder_StrBuilderTokenizer0.clone();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight(object0, 57, 'W');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2209()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-D[");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u000B', (int) '\u000B', '\u000B');
      StrBuilder strBuilder2 = strBuilder1.replaceAll("StrTokenizer", "StrTokenizer");
      StrBuilder strBuilder3 = new StrBuilder();
      StrBuilder strBuilder4 = strBuilder0.replaceAll("-m3W`2~fKDno.o", "-D[");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder3.new StrBuilderTokenizer();
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = strBuilder1.new StrBuilderTokenizer();
      char[] charArray0 = new char[4];
      charArray0[0] = '\\';
      charArray0[1] = 'g';
      charArray0[2] = '6';
      charArray0[3] = '\\';
      strBuilder3.buffer = charArray0;
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder5 = new StrBuilder();
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-');
      Object object0 = new Object();
      StrBuilder strBuilder7 = new StrBuilder(27);
      StrBuilder strBuilder8 = strBuilder5.deleteFirst("StrTokenizer");
      StrBuilder strBuilder9 = strBuilder8.trim();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder3.appendFixedWidthPadRight((Object) strBuilder4, 5, 'g');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1289()  throws Throwable  {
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
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder2.appendFixedWidthPadRight((Object) strBuilder_StrBuilderTokenizer0, 27, 'H');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test956()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("~");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u001D', (int) '\u001D', '\u001D');
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder0.replaceAll("~", "~");
      StrBuilder strBuilder4 = strBuilder1.setNullText("~");
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder2.new StrBuilderTokenizer();
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      StrTokenizer strTokenizer0 = strBuilder_StrBuilderTokenizer0.setQuoteMatcher(strMatcher_NoMatcher0);
      StrBuilder strBuilder5 = strBuilder1.appendFixedWidthPadRight(27, 27, '-');
      StrBuilder strBuilder6 = new StrBuilder(27);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder2.appendFixedWidthPadRight((Object) strBuilder_StrBuilderTokenizer0, 27, 'H');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test124()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-1514));
      StrBuilder strBuilder1 = new StrBuilder("");
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = (StrBuilder.StrBuilderTokenizer)strBuilder_StrBuilderTokenizer0.clone();
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer2 = (StrBuilder.StrBuilderTokenizer)strBuilder_StrBuilderTokenizer0.setIgnoredMatcher(strMatcher_NoMatcher0);
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object0 = new Object();
      StrBuilder strBuilder4 = new StrBuilder(48);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer3 = (StrBuilder.StrBuilderTokenizer)strBuilder_StrBuilderTokenizer1.clone();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight((Object) strBuilder_StrBuilderTokenizer3, 27, '~');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder((-1514));
      StrBuilder strBuilder1 = new StrBuilder("");
      StrBuilder strBuilder2 = new StrBuilder("");
      StrBuilder strBuilder3 = strBuilder0.appendFixedWidthPadRight(48, 27, '-');
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer1 = (StrBuilder.StrBuilderTokenizer)strBuilder_StrBuilderTokenizer0.clone();
      boolean boolean0 = strBuilder_StrBuilderTokenizer0.isEmptyTokenAsNull();
      Object object0 = new Object();
      StrBuilder strBuilder4 = new StrBuilder(48);
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer2 = (StrBuilder.StrBuilderTokenizer)strBuilder_StrBuilderTokenizer1.clone();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder0.appendFixedWidthPadRight((Object) strBuilder_StrBuilderTokenizer2, 27, '~');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test387()  throws Throwable  {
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
      StrMatcher strMatcher1 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder5 = new StrBuilder(27);
      StrBuilder strBuilder6 = strBuilder5.appendFixedWidthPadRight(27, 27, '-');
      Object object0 = new Object();
      StrBuilder strBuilder7 = new StrBuilder(27);
      StrBuilder strBuilder8 = strBuilder5.deleteFirst("StrTokenizer");
      StrBuilder strBuilder9 = strBuilder8.trim();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder7.appendFixedWidthPadRight((Object) strMatcher0, 34, '\\');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2503()  throws Throwable  {
    try {
      StrBuilder strBuilder0 = new StrBuilder("-D[");
      StrBuilder strBuilder1 = strBuilder0.appendFixedWidthPadRight((int) '\u000B', (int) '\u000B', '\u000B');
      StrMatcher.NoMatcher strMatcher_NoMatcher0 = new StrMatcher.NoMatcher();
      StrBuilder.StrBuilderTokenizer strBuilder_StrBuilderTokenizer0 = strBuilder1.new StrBuilderTokenizer();
      char[] charArray0 = new char[9];
      charArray0[0] = '^';
      charArray0[1] = '~';
      charArray0[2] = 'g';
      charArray0[3] = '=';
      charArray0[4] = '/';
      charArray0[5] = 'T';
      charArray0[6] = 'm';
      charArray0[7] = 'h';
      charArray0[8] = '>';
      StrMatcher strMatcher0 = StrMatcher.charSetMatcher(charArray0);
      StrBuilder strBuilder2 = new StrBuilder();
      StrBuilder strBuilder3 = strBuilder2.appendFixedWidthPadRight((-942), 116, '8');
      Object object0 = new Object();
      StrBuilder strBuilder4 = new StrBuilder((-1571));
      StrBuilder strBuilder5 = strBuilder2.deleteFirst("");
      StrBuilder strBuilder6 = strBuilder5.deleteFirst(strMatcher0);
      StrBuilder strBuilder7 = strBuilder4.trim();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      strBuilder5.appendFixedWidthPadRight((Object) strMatcher0, 8, 'h');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}