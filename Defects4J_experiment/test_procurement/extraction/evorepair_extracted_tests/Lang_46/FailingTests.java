// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.io.StringWriter;
import java.io.Writer;
import java.lang.System;
import java.nio.Buffer;
import java.nio.CharBuffer;
import org.apache.commons.lang.StringEscapeUtils;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class FailingTests {

public void test17469()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeJava("/");
      String string1 = StringEscapeUtils.escapeJava_original("/");
      String string2 = StringEscapeUtils.escapeJava_original("/");
      String string3 = StringEscapeUtils.unescapeHtml("/");
      String string4 = StringEscapeUtils.escapeJava("\\/");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17382()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeXml("/");
      String string1 = StringEscapeUtils.escapeJava_original("/");
      String string2 = StringEscapeUtils.unescapeJava("/");
      String string3 = StringEscapeUtils.escapeHtml("");
      String string4 = "\\u0";
      String string5 = StringEscapeUtils.escapeJava(string4);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16966()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeJava("/");
      String string1 = StringEscapeUtils.escapeJava_original("/");
      String string2 = StringEscapeUtils.escapeJava_original("/");
      String string3 = StringEscapeUtils.escapeHtml("");
      String string4 = StringEscapeUtils.escapeJava("\\/");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15368()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeCsv("/");
      String string1 = StringEscapeUtils.escapeJava_original("/");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14949()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeCsv("/");
      String string1 = StringEscapeUtils.escapeJava_original("/");
      String string2 = StringEscapeUtils.escapeCsv("/");
      String string3 = StringEscapeUtils.escapeHtml("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17274()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/eP");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16644()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava(" /U.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17184()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeXml("/");
      String string1 = StringEscapeUtils.escapeJava_original("/");
      String string2 = StringEscapeUtils.unescapeJava("/");
      String string3 = StringEscapeUtils.escapeHtml("N");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15029()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeXml("/");
      String string1 = StringEscapeUtils.escapeJava_original("/");
      String string2 = StringEscapeUtils.unescapeJava("/");
      String string3 = StringEscapeUtils.escapeHtml("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16458()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeHtml("/");
      String string1 = StringEscapeUtils.escapeJava("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17065()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava(")Y$)[/=4BkU3OZpSm");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17486()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16718()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeJava("/");
      String string1 = StringEscapeUtils.escapeJava_original("/");
      String string2 = StringEscapeUtils.escapeHtml("/");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2864()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeHtml((String) null);
      String string1 = StringEscapeUtils.unescapeJavaScript("I");
      String string2 = StringEscapeUtils.escapeJava_original("");
      String string3 = StringEscapeUtils.unescapeXml("dk/DiU_im yT");
      String string4 = StringEscapeUtils.escapeHtml("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("yPO0d/0$ANnQ");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2167()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJavaScript("AN*`?j*:xZ7KyM");
      String string1 = StringEscapeUtils.unescapeJava("AN*`?j*:xZ7KyM");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1384()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeCsv(">j%U=>:j@2Ckt");
      String string1 = StringEscapeUtils.unescapeJavaScript(">j%U=>:j@2Ckt");
      String string2 = StringEscapeUtils.escapeJava_original(">j%U=>:j@2Ckt");
      String string3 = "\\u000";
      String string4 = StringEscapeUtils.unescapeXml(string3);
      String string5 = StringEscapeUtils.escapeHtml(">j%U=>:j@2Ckt");
      String string6 = StringEscapeUtils.unescapeCsv("");
      String string7 = StringEscapeUtils.escapeJava_original(">j%U=>:j@2Ckt");
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) "dk/Di_im yT");
      stringWriter0.close();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null
      StringEscapeUtils.escapeJavaScript((Writer) null, "/)-P${_");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test78()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeXml("/");
      String string1 = StringEscapeUtils.escapeJava_original("/");
      StringWriter stringWriter0 = new StringWriter(32);
      char char0 = 'u';
      char[] charArray0 = new char[8];
      charArray0[0] = 'u';
      charArray0[1] = 'u';
      charArray0[2] = 'u';
      charArray0[3] = 'u';
      charArray0[4] = 'u';
      charArray0[5] = 'u';
      charArray0[6] = 'u';
      charArray0[7] = 'u';
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      stringWriter0.write(charArray0, 32, 32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test52()  throws Throwable  {
    try {
      String string0 = "''";
      String string1 = StringEscapeUtils.unescapeJavaScript("''");
      String string2 = StringEscapeUtils.escapeJavaScript("''");
      String string3 = StringEscapeUtils.escapeXml("''");
      StringWriter stringWriter0 = new StringWriter();
      char[] charArray0 = new char[0];
      stringWriter0.write(charArray0);
      stringWriter0.close();
      StringWriter stringWriter1 = stringWriter0.append('<');
      String string4 = "";
      stringWriter1.flush();
      StringEscapeUtils.escapeJava((Writer) stringWriter0, "");
      stringWriter0.write(charArray0);
      String string5 = StringEscapeUtils.unescapeCsv("''");
      StringWriter stringWriter2 = stringWriter1.append((CharSequence) "");
      stringWriter0.write(charArray0, 0, 0);
      StringWriter stringWriter3 = stringWriter1.append((CharSequence) "''", 0, 0);
      stringWriter1.write(0);
      StringWriter stringWriter4 = stringWriter1.append('<');
      String string6 = StringEscapeUtils.escapeJavaScript("trade");
      String string7 = StringEscapeUtils.unescapeJava("5)]AKLZ");
      StringEscapeUtils.escapeJavaScript((Writer) stringWriter1, "5)]AKLZ");
      String string8 = StringEscapeUtils.escapeSql("''");
      String string9 = StringEscapeUtils.escapeJava_original("''''");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 4095
      stringWriter0.write("''''", 4095, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2348()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("P0UtOv_/=U1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test40()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeJava("");
      StringWriter stringWriter0 = new StringWriter(0);
      stringWriter0.close();
      stringWriter0.flush();
      StringEscapeUtils.escapeJavaScript((Writer) stringWriter0, "");
      String string1 = "8482";
      stringWriter0.write("", 0, 0);
      StringEscapeUtils.escapeXml((Writer) stringWriter0, "8482");
      String string2 = StringEscapeUtils.unescapeJavaScript("8482");
      int int0 = 148;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 148
      stringWriter0.append((CharSequence) "8482", 0, 148);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test38()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      String string0 = "\\u";
      StringWriter stringWriter1 = stringWriter0.append('/');
      String string1 = StringEscapeUtils.escapeJava_original(string0);
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap((CharSequence) "\\u", 81, 81);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test20()  throws Throwable  {
    try {
      String string0 = "aelig";
      String string1 = StringEscapeUtils.escapeJava("aelig");
      String string2 = StringEscapeUtils.unescapeHtml("aelig");
      StringWriter stringWriter0 = new StringWriter(0);
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) "aelig");
      StringWriter stringWriter2 = stringWriter0.append('5');
      char[] charArray0 = new char[4];
      charArray0[0] = '5';
      charArray0[1] = '5';
      charArray0[2] = '5';
      charArray0[3] = '5';
      stringWriter0.write(charArray0, 0, 0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1060
      stringWriter0.append((CharSequence) "aelig", (-1060), 3004);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test2348()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("P0UtOv_/=U1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17786()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJavaScript("/");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21368()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/&7x$zY 'U");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21364()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("JR2] gCP!/Ci*o\u0000");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21490()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21755()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJavaScript("JR2] gP!/i*o\u0000");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("JR2] gP!/i*o\\0");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21758()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("YS;!Y/w");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2750()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJavaScript("{x3}W/,.s");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("{x3}W/,.s");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2030()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJavaScript("xlEzF(/Z");
      CharBuffer charBuffer0 = CharBuffer.wrap((CharSequence) "xlEzF(/Z");
      String string1 = StringEscapeUtils.escapeXml("xlEzF(/Z");
      String string2 = StringEscapeUtils.escapeJava("x!b*iHl");
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) "x!b*iHl");
      StringEscapeUtils.escapeCsv((Writer) stringWriter0, "defects4j.instrumentation.enabled");
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      String string3 = StringEscapeUtils.unescapeJavaScript("/");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test408()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeXml("{x3}W/,.s");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("{x3}W/,.s");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15505()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeCsv("/");
      String string1 = StringEscapeUtils.escapeJava("bPl=8eDq4!D");
      String string2 = StringEscapeUtils.escapeJavaScript("org.apache.commons.lang.StringEscapeUtils");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15473()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeCsv("/");
      String string1 = StringEscapeUtils.escapeJava("bPl=8eDq4!D");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13974()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava((String) null);
      String string1 = StringEscapeUtils.unescapeJava((String) null);
      String string2 = "\\u000";
      String string3 = StringEscapeUtils.escapeCsv(string2);
      String string4 = StringEscapeUtils.escapeJava_original("/`|>:@yh^WQ0S#`{W2");
      String string5 = StringEscapeUtils.unescapeXml((String) null);
      String string6 = StringEscapeUtils.escapeCsv((String) null);
      String string7 = StringEscapeUtils.escapeHtml((String) null);
      String string8 = StringEscapeUtils.escapeJavaScript("/`|>:@yh^WQ0S#`{W2");
      String string9 = StringEscapeUtils.escapeJavaScript(string3);
      String string10 = StringEscapeUtils.escapeXml("jqJV:*dW");
      String string11 = StringEscapeUtils.unescapeJava("WRsI}h/1}:hWs~Kf");
      String string12 = "\\u0";
      String string13 = StringEscapeUtils.escapeJavaScript(string12);
      String string14 = StringEscapeUtils.escapeJavaScript("jqJV:*dW");
      String string15 = StringEscapeUtils.escapeCsv("jqJV:*dW");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("WRsI}h/1}

public void test12492()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava((String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("!0/l;}l;,~_>ETf^N");
    }

public void test14941()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("o4}/ b+'x%*ghvig,n");
    }

public void test14285()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava((String) null);
      String string1 = StringEscapeUtils.unescapeJava((String) null);
      String string2 = StringEscapeUtils.escapeJava("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("E3m%oV<F/!5g3");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12371()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava((String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("Ox]wZ yq8p8/R*");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15173()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("| J21S%Q=9QL=/d*J6");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15586()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava(" \t\r\n\b");
      String string1 = StringEscapeUtils.escapeCsv(" \t\r\n\b");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("~H/-xz");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14835()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava(" \t\r\n\b");
      String string1 = StringEscapeUtils.escapeCsv(" \t\r\n\b");
      StringWriter stringWriter0 = new StringWriter(102);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("~H/-xz");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14179()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeCsv("/");
      String string1 = StringEscapeUtils.escapeJava("");
      String string2 = StringEscapeUtils.escapeJavaScript("/");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15127()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15487()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("Ox]wZ yq8p8/R*");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15117()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava(";MRA>/.pR9_)PT]F.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14636()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("!0/l;}l;,~_>ETf^N");
    }

public void test3713()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeXml("Igrave");
      String string1 = StringEscapeUtils.escapeJava_original("/DR");
      String string2 = StringEscapeUtils.unescapeCsv("yA{|d'u#}[EdU+q|WT");
      String string3 = StringEscapeUtils.unescapeCsv("yA{|d'u#}[EdU+q|WT");
      String string4 = StringEscapeUtils.escapeXml("Igrave");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/DR");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1533()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("D_]n?p]?!O 1pw+{.");
      StringWriter stringWriter0 = new StringWriter();
      String string1 = "pa}1,";
      Writer writer0 = null;
      String string2 = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null
      StringEscapeUtils.escapeJava((Writer) null, (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1509()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeJavaScript("7/B");
      String string1 = StringEscapeUtils.escapeSql("The Writer must not be null");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("7/B");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4913()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/DR");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18438()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeCsv("/");
      String string1 = StringEscapeUtils.escapeJava("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17804()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeXml("/");
      String string1 = StringEscapeUtils.escapeJava("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17307()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeCsv("/");
      String string1 = StringEscapeUtils.escapeJava("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16514()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeXml("");
      String string1 = StringEscapeUtils.escapeJava("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18971()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      String string0 = StringEscapeUtils.escapeJavaScript("");
      StringWriter stringWriter1 = new StringWriter();
      StringWriter stringWriter2 = stringWriter0.append((CharSequence) "");
      stringWriter2.write("8V8/6MgF|5t5=!h");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("&a\\3/<x*;?3");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15111()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("");
      StringWriter stringWriter0 = new StringWriter();
      String string1 = StringEscapeUtils.escapeJavaScript("8V8/6MgF|5t5=!h");
      StringWriter stringWriter1 = new StringWriter();
      StringWriter stringWriter2 = stringWriter1.append((CharSequence) "");
      stringWriter1.write("8V8/6MgF|5t5=!h");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("8V8/6MgF|5t5=!h");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14739()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) "/");
      StringWriter stringWriter2 = stringWriter1.append((CharSequence) "/");
      stringWriter1.close();
      stringWriter2.close();
      stringWriter2.write("/");
      String string0 = StringEscapeUtils.escapeJava("J(.2Q<+Yez$]pk1}%J");
      String string1 = StringEscapeUtils.escapeJavaScript("/");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    }

public void test6821()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("");
      StringWriter stringWriter0 = new StringWriter();
      String string1 = StringEscapeUtils.escapeJavaScript("8V8/6MgF|5t5=!h");
      StringWriter stringWriter1 = new StringWriter();
      StringWriter stringWriter2 = stringWriter1.append((CharSequence) "");
      stringWriter1.write("8V8/6MgF|5t5=!h");
      stringWriter2.write("8V8/6MgF|5t5=!h");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("8V8/6MgF|5t5=!h");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14269()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("");
      String string1 = StringEscapeUtils.escapeJavaScript("8V8/6MgF|5t5=!h");
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) "");
      stringWriter0.write("8V8/6MgF|5t5=!h");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("8V8/6MgF|5t5=!h");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16390()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) "/");
      StringWriter stringWriter2 = stringWriter1.append((CharSequence) "/");
      char[] charArray0 = new char[6];
      charArray0[0] = 'M';
      charArray0[1] = 'g';
      charArray0[2] = 'U';
      charArray0[3] = '<';
      charArray0[4] = '0';
      charArray0[5] = 'o';
      stringWriter0.write(charArray0);
      stringWriter1.close();
      stringWriter0.write(12);
      stringWriter2.close();
      stringWriter2.write("/");
      String string0 = StringEscapeUtils.escapeJava("J(.2Q<+Yez$]pk1}%J");
      String string1 = StringEscapeUtils.escapeJavaScript("/");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    }

public void test18927()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6641()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      StringEscapeUtils.escapeJava((Writer) stringWriter0, "k-x-a\"3?E@Po/ex");
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      String string0 = StringEscapeUtils.unescapeJavaScript("iCd>");
      String string1 = StringEscapeUtils.escapeSql("/");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("k-x-a\"3?E@Po/ex");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2108()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("");
      StringWriter stringWriter0 = new StringWriter();
      String string1 = StringEscapeUtils.escapeJavaScript("8V8/6MgF|5t5=!h");
      StringWriter stringWriter1 = new StringWriter(107);
      stringWriter1.write("8V8/6MgF|5t5=!h");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("8V8/6MgF|5t5=!h");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1104()  throws Throwable  {
    try {
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      StringWriter stringWriter0 = new StringWriter();
      String string0 = StringEscapeUtils.escapeJava("y*ec ,YzS*S&8SL");
      StringEscapeUtils stringEscapeUtils1 = new StringEscapeUtils();
      String string1 = StringEscapeUtils.unescapeJava((String) null);
      String string2 = StringEscapeUtils.escapeJavaScript((String) null);
      StringWriter stringWriter1 = stringWriter0.append('g');
      StringEscapeUtils.escapeCsv((Writer) stringWriter1, (String) null);
      StringEscapeUtils stringEscapeUtils2 = new StringEscapeUtils();
      StringEscapeUtils.unescapeXml((Writer) stringWriter1, (String) null);
      StringEscapeUtils.escapeCsv((Writer) stringWriter1, "(hw;]|(b(%~IpJa");
      char[] charArray0 = new char[2];
      charArray0[0] = '';
      charArray0[1] = 'g';
      stringWriter0.write(charArray0);
      String string3 = StringEscapeUtils.escapeJava(".Xu(DQ>I5Z");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test298()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJavaScript((String) null);
      StringWriter stringWriter0 = new StringWriter();
      StringEscapeUtils.unescapeCsv((Writer) stringWriter0, "k-x-a\"3?E@Po/ex");
      String string1 = StringEscapeUtils.escapeHtml("y[");
      String string2 = StringEscapeUtils.escapeJavaScript("y[");
      String string3 = "\\u0";
      StringEscapeUtils.escapeCsv((Writer) stringWriter0, "ykmJxmG5=(;/c");
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      StringEscapeUtils.unescapeXml((Writer) stringWriter0, (String) null);
      StringEscapeUtils.escapeCsv((Writer) stringWriter0, "");
      char[] charArray0 = new char[8];
      charArray0[0] = 'Z';
      charArray0[1] = '1';
      charArray0[2] = ')';
      charArray0[3] = '\"';
      charArray0[4] = '';
      charArray0[5] = '8';
      charArray0[6] = 'r';
      charArray0[7] = '\'';
      stringWriter0.write(charArray0);
      String string4 = StringEscapeUtils.escapeJava(string3);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("k-x-a\"3?E@Po/ex");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1650()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("b+`/x.\"zK0X");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test40_dup1()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeXml("MwM?}SLUN+:]L");
      String string1 = StringEscapeUtils.escapeJava("The Writer must not be null");
      Writer writer0 = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null
      StringEscapeUtils.escapeJava((Writer) null, "The Writer must not be null");
    }

public void test14151()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava_original("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("_5X//MYN");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14945()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava_original("`\"0t/&k +T14NP");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("`\"0t/&k +T14NP");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13981()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeJavaScript("y`\"0t/&k +14NP");
      String string1 = StringEscapeUtils.escapeJavaScript("y`\"0t/&k +14NP");
      String string2 = StringEscapeUtils.escapeXml("y`\"0t/&k +14NP");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("y`\"0t/&k +14NP");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14611()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava(".jkwO8P(#)/\"jl=8x");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14327()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("@6%Dl{\".7;=9/l");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test14973()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/6>D{\".7N=9?l");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test15311()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      String string0 = StringEscapeUtils.escapeJava_original("/6>Dl{\".N=9/");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/6>Dl{\".N=9/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test15218()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test13876()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava(".jRkwO8P(#)/\"jl=8x");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5102()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeJavaScript("`\"0t/&k +14NP");
      String string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP");
      String string2 = StringEscapeUtils.escapeXml("`\"0t/&k +14NP");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("`\"0t/&k +14NP");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4741()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter(2160);
      stringWriter0.write("");
      StringWriter stringWriter1 = stringWriter0.append('d');
      StringWriter stringWriter2 = new StringWriter();
      StringWriter stringWriter3 = stringWriter2.append('_');
      StringWriter stringWriter4 = stringWriter2.append('d');
      String string0 = "\\u000";
      String string1 = StringEscapeUtils.escapeJava("");
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      StringEscapeUtils.escapeCsv((Writer) stringWriter4, string0);
      StringWriter stringWriter5 = stringWriter4.append('`');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4469()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava_original("`\"0t/&k +14NP");
      String string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP");
      String string2 = StringEscapeUtils.escapeXml("`\\\"0t\\/&k +14NP");
      String string3 = StringEscapeUtils.escapeJava("`\\\"0t\\/&k +14NP");
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      StringWriter stringWriter0 = new StringWriter(1207);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 1078
      stringWriter0.append((CharSequence) "`\\\"0t\\/&k +14NP", 1207, 1078);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1838()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append('9');
      StringWriter stringWriter2 = stringWriter0.append('9');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("`\"0t/&k +14NP");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test478()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append('T');
      String string0 = StringEscapeUtils.unescapeXml((String) null);
      StringEscapeUtils.escapeJava((Writer) stringWriter1, (String) null);
      String string1 = StringEscapeUtils.escapeSql("YdF#=Epy");
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      String string2 = StringEscapeUtils.unescapeHtml("");
      String string3 = "\\u0";
      String string4 = StringEscapeUtils.unescapeXml((String) null);
      String string5 = StringEscapeUtils.unescapeCsv((String) null);
      String string6 = StringEscapeUtils.unescapeXml(string3);
      StringWriter stringWriter2 = new StringWriter(13);
      StringEscapeUtils.escapeJava((Writer) stringWriter2, "");
      String string7 = StringEscapeUtils.escapeJava("[r?yl");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -18
      stringWriter0.write("/", (-18), (-18));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test80()  throws Throwable  {
    try {
      String string0 = "4gV:}mb1+e#cc4/]~";
      String string1 = StringEscapeUtils.unescapeHtml("4gV:}mb1+e#cc4/]~");
      String string2 = StringEscapeUtils.escapeJavaScript("4gV:}mb1+e#cc4/]~");
      StringWriter stringWriter0 = new StringWriter();
      String string3 = StringEscapeUtils.unescapeHtml("4gV:}mb1+e#cc4/]~");
      int int0 = 3312;
      int int1 = 19;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2467
      stringWriter0.write("", 147, (-2467));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14973()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/6>D{\".7N=9?l");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test15311()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      String string0 = StringEscapeUtils.escapeJava_original("/6>Dl{\".N=9/");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/6>Dl{\".N=9/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test15218()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test13876()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava(".jRkwO8P(#)/\"jl=8x");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5102()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeJavaScript("`\"0t/&k +14NP");
      String string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP");
      String string2 = StringEscapeUtils.escapeXml("`\"0t/&k +14NP");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("`\"0t/&k +14NP");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4741()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter(2160);
      stringWriter0.write("");
      StringWriter stringWriter1 = stringWriter0.append('d');
      StringWriter stringWriter2 = new StringWriter();
      StringWriter stringWriter3 = stringWriter2.append('_');
      StringWriter stringWriter4 = stringWriter2.append('d');
      String string0 = "\\u000";
      String string1 = StringEscapeUtils.escapeJava("");
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      StringEscapeUtils.escapeCsv((Writer) stringWriter4, string0);
      StringWriter stringWriter5 = stringWriter4.append('`');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4469()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava_original("`\"0t/&k +14NP");
      String string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP");
      String string2 = StringEscapeUtils.escapeXml("`\\\"0t\\/&k +14NP");
      String string3 = StringEscapeUtils.escapeJava("`\\\"0t\\/&k +14NP");
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      StringWriter stringWriter0 = new StringWriter(1207);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 1078
      stringWriter0.append((CharSequence) "`\\\"0t\\/&k +14NP", 1207, 1078);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1838()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append('9');
      StringWriter stringWriter2 = stringWriter0.append('9');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("`\"0t/&k +14NP");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test478()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append('T');
      String string0 = StringEscapeUtils.unescapeXml((String) null);
      StringEscapeUtils.escapeJava((Writer) stringWriter1, (String) null);
      String string1 = StringEscapeUtils.escapeSql("YdF#=Epy");
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      String string2 = StringEscapeUtils.unescapeHtml("");
      String string3 = "\\u0";
      String string4 = StringEscapeUtils.unescapeXml((String) null);
      String string5 = StringEscapeUtils.unescapeCsv((String) null);
      String string6 = StringEscapeUtils.unescapeXml(string3);
      StringWriter stringWriter2 = new StringWriter(13);
      StringEscapeUtils.escapeJava((Writer) stringWriter2, "");
      String string7 = StringEscapeUtils.escapeJava("[r?yl");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -18
      stringWriter0.write("/", (-18), (-18));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test80()  throws Throwable  {
    try {
      String string0 = "4gV:}mb1+e#cc4/]~";
      String string1 = StringEscapeUtils.unescapeHtml("4gV:}mb1+e#cc4/]~");
      String string2 = StringEscapeUtils.escapeJavaScript("4gV:}mb1+e#cc4/]~");
      StringWriter stringWriter0 = new StringWriter();
      String string3 = StringEscapeUtils.unescapeHtml("4gV:}mb1+e#cc4/]~");
      int int0 = 3312;
      int int1 = 19;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2467
      stringWriter0.write("", 147, (-2467));
    }

public void test15311()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      String string0 = StringEscapeUtils.escapeJava_original("/6>Dl{\".N=9/");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/6>Dl{\".N=9/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test15218()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test13876()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava(".jRkwO8P(#)/\"jl=8x");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5102()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeJavaScript("`\"0t/&k +14NP");
      String string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP");
      String string2 = StringEscapeUtils.escapeXml("`\"0t/&k +14NP");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("`\"0t/&k +14NP");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4741()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter(2160);
      stringWriter0.write("");
      StringWriter stringWriter1 = stringWriter0.append('d');
      StringWriter stringWriter2 = new StringWriter();
      StringWriter stringWriter3 = stringWriter2.append('_');
      StringWriter stringWriter4 = stringWriter2.append('d');
      String string0 = "\\u000";
      String string1 = StringEscapeUtils.escapeJava("");
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      StringEscapeUtils.escapeCsv((Writer) stringWriter4, string0);
      StringWriter stringWriter5 = stringWriter4.append('`');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test4469()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava_original("`\"0t/&k +14NP");
      String string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP");
      String string2 = StringEscapeUtils.escapeXml("`\\\"0t\\/&k +14NP");
      String string3 = StringEscapeUtils.escapeJava("`\\\"0t\\/&k +14NP");
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      StringWriter stringWriter0 = new StringWriter(1207);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 1078
      stringWriter0.append((CharSequence) "`\\\"0t\\/&k +14NP", 1207, 1078);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1838()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append('9');
      StringWriter stringWriter2 = stringWriter0.append('9');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("`\"0t/&k +14NP");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test478()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append('T');
      String string0 = StringEscapeUtils.unescapeXml((String) null);
      StringEscapeUtils.escapeJava((Writer) stringWriter1, (String) null);
      String string1 = StringEscapeUtils.escapeSql("YdF#=Epy");
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      String string2 = StringEscapeUtils.unescapeHtml("");
      String string3 = "\\u0";
      String string4 = StringEscapeUtils.unescapeXml((String) null);
      String string5 = StringEscapeUtils.unescapeCsv((String) null);
      String string6 = StringEscapeUtils.unescapeXml(string3);
      StringWriter stringWriter2 = new StringWriter(13);
      StringEscapeUtils.escapeJava((Writer) stringWriter2, "");
      String string7 = StringEscapeUtils.escapeJava("[r?yl");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -18
      stringWriter0.write("/", (-18), (-18));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test80()  throws Throwable  {
    try {
      String string0 = "4gV:}mb1+e#cc4/]~";
      String string1 = StringEscapeUtils.unescapeHtml("4gV:}mb1+e#cc4/]~");
      String string2 = StringEscapeUtils.escapeJavaScript("4gV:}mb1+e#cc4/]~");
      StringWriter stringWriter0 = new StringWriter();
      String string3 = StringEscapeUtils.unescapeHtml("4gV:}

public void test15218()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13876()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava(".jRkwO8P(#)/\"jl=8x");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5102()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeJavaScript("`\"0t/&k +14NP");
      String string1 = StringEscapeUtils.escapeJavaScript("`\"0t/&k +14NP");
      String string2 = StringEscapeUtils.escapeXml("`\"0t/&k +14NP");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("`\"0t/&k +14NP");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4741()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter(2160);
      stringWriter0.write("");
      StringWriter stringWriter1 = stringWriter0.append('d');
      StringWriter stringWriter2 = new StringWriter();
      StringWriter stringWriter3 = stringWriter2.append('_');
      StringWriter stringWriter4 = stringWriter2.append('d');
      String string0 = "\\u000";
      String string1 = StringEscapeUtils.escapeJava("");
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      StringEscapeUtils.escapeCsv((Writer) stringWriter4, string0);
      StringWriter stringWriter5 = stringWriter4.append('`');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1838()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append('9');
      StringWriter stringWriter2 = stringWriter0.append('9');
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("`\"0t/&k +14NP");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test76()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava_original("`\"0t/&k +14NP");
      String string1 = "9i&";
      String string2 = StringEscapeUtils.unescapeHtml("9i&");
      Writer writer0 = null;
      String string3 = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null
      StringEscapeUtils.escapeJava((Writer) null, (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2683()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("`\"0t/&k +14NP");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13635()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/b1+! &p7{2S");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test12180()  throws Throwable  {
    try {
      String string0 = "\\u000";
      String string1 = StringEscapeUtils.escapeJava_original("g/rU.1}fCDD+zK7 /`");
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) "g/rU.1}fCDD+zK7 /`");
      StringWriter stringWriter2 = stringWriter1.append((CharSequence) string0);
      stringWriter0.write(string0);
      StringWriter stringWriter3 = stringWriter1.append((CharSequence) "g/rU.1}

public void test13351()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("g/rU.1}fCDD+zK7 /`");
    }

public void test11561()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeXml("");
      String string1 = StringEscapeUtils.escapeJava("");
      StringWriter stringWriter0 = new StringWriter(1581);
      StringWriter stringWriter1 = stringWriter0.append('~');
      StringEscapeUtils.escapeXml((Writer) stringWriter1, "");
      StringEscapeUtils.unescapeXml((Writer) stringWriter0, "/");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12408()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava_original("/");
      StringWriter stringWriter0 = new StringWriter(15);
      StringEscapeUtils.unescapeXml((Writer) stringWriter0, "/");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13358()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11117()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava_original("/");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13538()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("e~xv/N_4k%z&f6");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1074()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      stringWriter0.flush();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("cyF|]b:A|/VQ.cTvH}'");
    }

public void test447()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJavaScript("e=>+sFa{?/");
      StringWriter stringWriter0 = new StringWriter();
      stringWriter0.write("", 0, 0);
      char[] charArray0 = new char[9];
      charArray0[0] = ')';
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null
      StringEscapeUtils.escapeJavaScript((Writer) null, "]##?|.U");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test38()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJavaScript("e=>+sFa{?/");
      StringWriter stringWriter0 = new StringWriter();
      String string1 = "";
      stringWriter0.write("", 0, 0);
      char char0 = ')';
      String string2 = ";";
      char[] charArray0 = new char[9];
      charArray0[0] = ')';
      charArray0[1] = ')';
      charArray0[2] = ')';
      charArray0[3] = ')';
      charArray0[4] = ')';
      charArray0[5] = 'g';
      charArray0[6] = ')';
      charArray0[7] = ')';
      charArray0[8] = ')';
      stringWriter0.write(charArray0);
      int int0 = (-51);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -51
      stringWriter0.write(";", 0, (-51));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test20()  throws Throwable  {
    try {
      String string0 = "Zhk";
      String string1 = StringEscapeUtils.escapeJava_original("Zhk");
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append('(');
      int int0 = (-1795);
      int int1 = 894;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1795
      stringWriter1.append((CharSequence) "Zhk", (-1795), 894);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test16()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      stringWriter0.flush();
      stringWriter0.close();
      StringEscapeUtils.escapeJavaScript((Writer) stringWriter0, "f<j`|n8");
      String string0 = StringEscapeUtils.unescapeCsv("f<j`|n8");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 4448
      stringWriter0.write("M:wXX5q", 2224, 2224);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test10()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava_original("");
      String string1 = StringEscapeUtils.escapeXml("");
      String string2 = StringEscapeUtils.unescapeJavaScript("");
      StringWriter stringWriter0 = new StringWriter(0);
      String string3 = StringEscapeUtils.unescapeJavaScript("");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -853
      stringWriter0.append((CharSequence) "", 0, (-853));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3461()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("cyF|]b:A|/VQ.cTvH}'");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test38()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJavaScript("e=>+sFa{?/");
      StringWriter stringWriter0 = new StringWriter();
      String string1 = "";
      stringWriter0.write("", 0, 0);
      char char0 = ')';
      String string2 = ";";
      char[] charArray0 = new char[9];
      charArray0[0] = ')';
      charArray0[1] = ')';
      charArray0[2] = ')';
      charArray0[3] = ')';
      charArray0[4] = ')';
      charArray0[5] = 'g';
      charArray0[6] = ')';
      charArray0[7] = ')';
      charArray0[8] = ')';
      stringWriter0.write(charArray0);
      int int0 = (-51);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -51
      stringWriter0.write(";", 0, (-51));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test20()  throws Throwable  {
    try {
      String string0 = "Zhk";
      String string1 = StringEscapeUtils.escapeJava_original("Zhk");
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append('(');
      int int0 = (-1795);
      int int1 = 894;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1795
      stringWriter1.append((CharSequence) "Zhk", (-1795), 894);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test16()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      stringWriter0.flush();
      stringWriter0.close();
      StringEscapeUtils.escapeJavaScript((Writer) stringWriter0, "f<j`|n8");
      String string0 = StringEscapeUtils.unescapeCsv("f<j`|n8");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 4448
      stringWriter0.write("M:wXX5q", 2224, 2224);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test10()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava_original("");
      String string1 = StringEscapeUtils.escapeXml("");
      String string2 = StringEscapeUtils.unescapeJavaScript("");
      StringWriter stringWriter0 = new StringWriter(0);
      String string3 = StringEscapeUtils.unescapeJavaScript("");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -853
      stringWriter0.append((CharSequence) "", 0, (-853));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3461()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("cyF|]b:A|/VQ.cTvH}'");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3461()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("cyF|]b:A|/VQ.cTvH}'");
    }

public void test20976()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJavaScript("/");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14557()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJavaScript("M/-fx.3]D_d\"J;");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("M/-fx.3]D_d\"J;");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20454()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("IR8CmB.q!'kn,/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16408()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20824()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20277()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("ZcVa/9Nq40Hev^0t");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20869()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("IR8CmB.q'kn,'/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9189()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJavaScript("4/UGJo#hO6_gs2*R");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("4/UGJo#hO6_gs2*R");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3876()  throws Throwable  {
    try {
      Writer writer0 = null;
      StringWriter stringWriter0 = new StringWriter(32);
      StringEscapeUtils.escapeHtml((Writer) stringWriter0, "");
      String string0 = StringEscapeUtils.escapeJava((String) null);
      String string1 = StringEscapeUtils.unescapeHtml("_:`m\"g v\"QY7s");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null
      StringEscapeUtils.escapeJava((Writer) null, "_:`m\"g v\"QY7s");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20977()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJavaScript("E6yu/PWf}ye-");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("E6yu/PWf}

public void test20867()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava_original("E6yu/PWf}ye-");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("E6yu/PWf}

public void test20141()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava_original("/");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("/");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20261()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava(" \t\r\n\b");
      StringWriter stringWriter0 = new StringWriter();
      String string1 = StringEscapeUtils.escapeCsv(" \t\r\n\b");
      String string2 = StringEscapeUtils.escapeJava_original("2 Ve$\"2ev]e(");
      String string3 = StringEscapeUtils.escapeJava_original("_iDQ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      StringEscapeUtils.escapeJava("Q1WGi)}/oR^2V0");
    }

}