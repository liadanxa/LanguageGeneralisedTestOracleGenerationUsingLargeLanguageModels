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

public class PassingTests {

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

public void test866()  throws Throwable  {
    try {
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      String string0 = "mdash";
      String string1 = StringEscapeUtils.escapeJava("mdash");
      Writer writer0 = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null
      StringEscapeUtils.escapeJavaScript((Writer) null, "mdash");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test52_dup1()  throws Throwable  {
    try {
      String string0 = "\"My'Z'hv";
      String string1 = StringEscapeUtils.escapeJava_original("\"My'Z'hv");
      String string2 = "@`";
      String string3 = StringEscapeUtils.escapeJava("@`");
      int int0 = (-1563);
      StringWriter stringWriter0 = null;
      stringWriter0 = new StringWriter((-1563));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJavaScript("eg0>DUQ_");
      StringWriter stringWriter0 = new StringWriter();
      stringWriter0.write("KK");
      StringEscapeUtils.escapeJava((Writer) stringWriter0, "eg0>DUQ_");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 4095
      stringWriter0.append((CharSequence) "eg0>DUQ_", 4095, 4095);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6962()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("");
      String string1 = StringEscapeUtils.unescapeJava("");
      String string2 = StringEscapeUtils.escapeCsv("");
      String string3 = StringEscapeUtils.escapeJava_original("");
      String string4 = StringEscapeUtils.unescapeXml("o4}/ b+'x%*ghvig,n");
      String string5 = StringEscapeUtils.escapeCsv("zwnj");
      String string6 = StringEscapeUtils.escapeJava("");
      StringWriter stringWriter0 = new StringWriter(138);
      String string7 = StringEscapeUtils.escapeJavaScript("o4}

public void test20_dup1()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter(44);
      stringWriter0.write("");
      StringEscapeUtils.unescapeXml((Writer) stringWriter0, "MuQVMo~Mk");
      StringEscapeUtils.escapeJava((Writer) stringWriter0, "MuQVMo~Mk");
      String string0 = StringEscapeUtils.unescapeHtml("MuQVMo~Mk");
      String string1 = StringEscapeUtils.unescapeXml("MuQVMo~Mk");
      String string2 = StringEscapeUtils.escapeXml("MuQVMo~Mk");
      StringEscapeUtils.escapeXml((Writer) stringWriter0, "MuQVMo~Mk");
      StringEscapeUtils.unescapeXml((Writer) stringWriter0, "wBDZ=f`\u0007");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 88
      stringWriter0.write("xZ+W`VQ6)`Xuqu;", 44, 44);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3090()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("@`3KVNX");
      String string1 = StringEscapeUtils.escapeJava_original(" Hi)/ 1G");
      StringWriter stringWriter0 = null;
      stringWriter0 = new StringWriter((-67));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeHtml(";_u>]q0gY$ED;LJ9a");
      String string1 = StringEscapeUtils.escapeJava("KVE%g]3G=yzg-#5$u%");
      String string2 = "there4";
      String string3 = StringEscapeUtils.escapeJava_original("there4");
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append('4');
      int int0 = 308;
      char[] charArray0 = new char[6];
      charArray0[0] = '4';
      charArray0[1] = '4';
      charArray0[2] = '4';
      charArray0[3] = '4';
      charArray0[4] = '4';
      charArray0[5] = '4';
      CharBuffer charBuffer0 = CharBuffer.wrap(charArray0);
      StringWriter stringWriter2 = stringWriter0.append((CharSequence) charBuffer0);
      stringWriter0.close();
      char[] charArray1 = new char[3];
      charArray1[0] = '^';
      charArray1[1] = '4';
      charArray1[2] = '4';
      stringWriter1.write(charArray1);
      StringWriter stringWriter3 = stringWriter0.append((CharSequence) "KVE%g]3G=yzg-#5$u%");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 308
      stringWriter1.append((CharSequence) ";_u>]q0gY$ED;LJ9a", 308, 308);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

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

public void test8()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      String string0 = StringEscapeUtils.escapeJava("GD%<~MS_`a*(}b{@oW");
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) "GD%<~MS_`a*(}b{@oW");
      int int0 = 960;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 960
      stringWriter1.write("", 0, 960);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20872()  throws Throwable  {
    try {
      String string0 = "";
      String string1 = StringEscapeUtils.escapeJava("");
      String string2 = StringEscapeUtils.escapeJava("org.apache.commons.lang.StringEscapeUtils");
      char[] charArray0 = new char[3];
      charArray0[0] = '|';
      charArray0[1] = '|';
      charArray0[2] = '|';
      String string3 = StringEscapeUtils.unescapeJava("$TnObjIN");
      String string4 = StringEscapeUtils.escapeJavaScript("t?G}*qt_eXnj: dE1l");
      String string5 = StringEscapeUtils.escapeXml("");
      StringWriter stringWriter0 = new StringWriter(77);
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) "");
      String string6 = "\\u000";
      StringWriter stringWriter2 = stringWriter1.append('I');
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 442
      stringWriter0.write(string6, 9, 433);
    }

public void test867()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("8k*'F4IdqWm-s");
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append('(');
      CharBuffer charBuffer0 = CharBuffer.wrap((CharSequence) "8k*'F4IdqWm-s");
      StringWriter stringWriter2 = stringWriter0.append((CharSequence) "8k*'F4IdqWm-s");
      int int0 = (-679);
      int int1 = 60;
      char[] charArray0 = new char[5];
      charArray0[0] = '(';
      charArray0[1] = '(';
      charArray0[2] = '(';
      charArray0[3] = 'W';
      int int2 = 285;
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      CharBuffer.wrap(charArray0, 60, 285);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test76_dup1()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava_original((String) null);
      String string1 = StringEscapeUtils.escapeHtml("uwjUe?`0.$2Jg,v");
      String string2 = StringEscapeUtils.escapeSql((String) null);
      String string3 = StringEscapeUtils.escapeSql((String) null);
      String string4 = null;
      String string5 = StringEscapeUtils.escapeJava((String) null);
      String string6 = StringEscapeUtils.escapeCsv((String) null);
      String string7 = StringEscapeUtils.escapeHtml((String) null);
      Writer writer0 = null;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      StringEscapeUtils.unescapeCsv((Writer) null, "Vzc7@:]G?/HTNjK");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8_dup1()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter(92);
      String string0 = "";
      String string1 = StringEscapeUtils.escapeJava("");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1115
      stringWriter0.append((CharSequence) "", (-1115), (-1115));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test644()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJavaScript("Khd4um @5Ab6|$");
      String string1 = StringEscapeUtils.unescapeHtml("Khd4um @5Ab6|$");
      String string2 = StringEscapeUtils.unescapeJavaScript("");
      String string3 = StringEscapeUtils.escapeJava((String) null);
      StringWriter stringWriter0 = new StringWriter(2050);
      char[] charArray0 = new char[8];
      charArray0[0] = '@';
      charArray0[1] = '@';
      charArray0[2] = '@';
      charArray0[3] = '@';
      charArray0[4] = '@';
      charArray0[5] = '@';
      charArray0[6] = '=';
      charArray0[7] = '@';
      stringWriter0.write(charArray0);
      String string4 = StringEscapeUtils.escapeHtml("Khd4um @5Ab6|$");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 2050
      stringWriter0.append((CharSequence) "Khd4um @5Ab6|$", 107, 2050);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeHtml("");
      String string1 = StringEscapeUtils.escapeCsv("");
      String string2 = StringEscapeUtils.unescapeJava("");
      String string3 = StringEscapeUtils.escapeJavaScript("");
      String string4 = "\\P&C";
      String string5 = StringEscapeUtils.unescapeHtml("P&C");
      String string6 = StringEscapeUtils.unescapeJavaScript("");
      String string7 = StringEscapeUtils.unescapeJavaScript("P&C");
      StringWriter stringWriter0 = new StringWriter(146);
      char[] charArray0 = new char[3];
      charArray0[0] = '}';
      charArray0[1] = '=';
      charArray0[2] = '@';
      stringWriter0.write(charArray0);
      String string8 = "";
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 146
      stringWriter0.append((CharSequence) "P&C", 146, 146);
    }

public void test12()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("sup2");
      String string1 = StringEscapeUtils.escapeHtml("sup2");
      String string2 = StringEscapeUtils.unescapeJavaScript("sup2");
      StringWriter stringWriter0 = new StringWriter();
      char[] charArray0 = new char[3];
      charArray0[0] = 'z';
      charArray0[1] = 'w';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 68
      stringWriter0.write("i<wrik@(Ksv5", 34, 34);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8_dup2()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("");
      String string1 = StringEscapeUtils.unescapeXml("");
      String string2 = "_VQ1>l'";
      String string3 = StringEscapeUtils.unescapeJavaScript("_VQ1>l'");
      String string4 = StringEscapeUtils.escapeXml("");
      String string5 = StringEscapeUtils.escapeJava_original((String) null);
      StringWriter stringWriter0 = new StringWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -312
      stringWriter0.append((CharSequence) "", 0, (-312));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17876()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("&ckgG#0pXXzf9[ux");
      String string1 = "211";
      String string2 = StringEscapeUtils.escapeJavaScript("211");
      StringWriter stringWriter0 = new StringWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -5216
      stringWriter0.append((CharSequence) "211", (-5216), (-923));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test751()  throws Throwable  {
    try {
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      String string0 = "<4QThfn[oFI1^a}C";
      StringWriter stringWriter0 = new StringWriter(0);
      stringWriter0.flush();
      stringWriter0.write("Unable to parse unicode value: ");
      StringEscapeUtils.escapeJava((Writer) stringWriter0, "-YmpP(i/KXDM}

public void test66()  throws Throwable  {
    try {
      String string0 = "";
      String string1 = StringEscapeUtils.escapeXml("");
      String string2 = StringEscapeUtils.escapeJava_original("");
      String string3 = null;
      String string4 = StringEscapeUtils.escapeJava_original((String) null);
      String string5 = StringEscapeUtils.escapeXml((String) null);
      String string6 = StringEscapeUtils.unescapeJavaScript("");
      String string7 = StringEscapeUtils.escapeXml("2^gZT7ciJ{@");
      String string8 = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null
      StringEscapeUtils.escapeJavaScript((Writer) null, "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test34()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava_original("mP$^/KWV*");
      String string1 = StringEscapeUtils.unescapeCsv("");
      StringWriter stringWriter0 = new StringWriter();
      stringWriter0.write(7);
      StringEscapeUtils.unescapeJavaScript((Writer) stringWriter0, "");
      stringWriter0.close();
      stringWriter0.write(767);
      StringEscapeUtils.escapeJavaScript((Writer) stringWriter0, "");
      stringWriter0.close();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -4807
      stringWriter0.append((CharSequence) "", 0, (-4807));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test28()  throws Throwable  {
    try {
      String string0 = "szlig";
      String string1 = StringEscapeUtils.escapeCsv("szlig");
      String string2 = "'|Hf6UFPW@|(\"";
      String string3 = StringEscapeUtils.escapeJava("'|Hf6UFPW@|(\"");
      StringWriter stringWriter0 = new StringWriter();
      char char0 = 'f';
      StringWriter stringWriter1 = stringWriter0.append('f');
      int int0 = 149;
      StringWriter stringWriter2 = stringWriter0.append('9');
      stringWriter0.close();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -149
      stringWriter1.append((CharSequence) "szlig", 149, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test28()  throws Throwable  {
    try {
      String string0 = "szlig";
      String string1 = StringEscapeUtils.escapeCsv("szlig");
      String string2 = "'|Hf6UFPW@|(\"";
      String string3 = StringEscapeUtils.escapeJava("'|Hf6UFPW@|(\"");
      StringWriter stringWriter0 = new StringWriter();
      char char0 = 'f';
      StringWriter stringWriter1 = stringWriter0.append('f');
      int int0 = 149;
      StringWriter stringWriter2 = stringWriter0.append('9');
      stringWriter0.close();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -149
      stringWriter1.append((CharSequence) "szlig", 149, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test779()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("deg");
      String string1 = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null
      StringEscapeUtils.escapeJavaScript((Writer) null, (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test44()  throws Throwable  {
    try {
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      StringWriter stringWriter0 = new StringWriter();
      String string0 = "org.apache.commons.lang.StringEscapeUtils";
      String string1 = StringEscapeUtils.escapeJava_original("org.apache.commons.lang.StringEscapeUtils");
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) "org.apache.commons.lang.StringEscapeUtils");
      char[] charArray0 = new char[3];
      charArray0[0] = 'u';
      charArray0[1] = 'a';
      charArray0[2] = 'n';
      stringWriter1.write(charArray0);
      stringWriter1.write((-2445));
      StringEscapeUtils.unescapeXml((Writer) stringWriter1, "org.apache.commons.lang.StringEscapeUtils");
      StringEscapeUtils.unescapeHtml((Writer) stringWriter0, "org.apache.commons.lang.StringEscapeUtils");
      String string2 = StringEscapeUtils.unescapeHtml("org.apache.commons.lang.StringEscapeUtils");
      String string3 = StringEscapeUtils.unescapeJavaScript("/");
      String string4 = StringEscapeUtils.unescapeJava("\"4R?.FG]jtookX");
      StringWriter stringWriter2 = null;
      stringWriter2 = new StringWriter((-2445));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5584()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeHtml("@VZu");
      String string1 = StringEscapeUtils.unescapeJava("Q}y5 h~0avtzy,6");
      String string2 = StringEscapeUtils.escapeHtml("Q}

public void test2877()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      String string0 = StringEscapeUtils.escapeHtml("@VZu");
      StringWriter stringWriter1 = stringWriter0.append('@');
      StringEscapeUtils.escapeHtml((Writer) stringWriter0, "Q}y5 h~0avtzy,6");
      stringWriter1.write("");
      String string1 = StringEscapeUtils.unescapeJava("Q}

public void test4()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeJava("");
      String string1 = StringEscapeUtils.escapeJava_original("");
      int int0 = (-811);
      StringWriter stringWriter0 = null;
      stringWriter0 = new StringWriter((-811));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3959()  throws Throwable  {
    try {
      String string0 = " \t\r\n\b";
      String string1 = StringEscapeUtils.escapeJava(" \t\r\n\b");
      String string2 = StringEscapeUtils.unescapeJavaScript(" \t\r\n\b");
      String string3 = "reg";
      String string4 = StringEscapeUtils.unescapeHtml("reg");
      StringWriter stringWriter0 = new StringWriter();
      stringWriter0.write(3279);
      int int0 = 75;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 75
      stringWriter0.append((CharSequence) " \t\r\n\b", 18, 75);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test28_dup1()  throws Throwable  {
    try {
      String string0 = "pG_\\q \"";
      String string1 = StringEscapeUtils.unescapeCsv("pG_q \"");
      String string2 = StringEscapeUtils.escapeJava((String) null);
      StringWriter stringWriter0 = new StringWriter(0);
      StringWriter stringWriter1 = stringWriter0.append('K');
      StringWriter stringWriter2 = stringWriter1.append((CharSequence) "pG_q \"");
      char[] charArray0 = new char[2];
      charArray0[0] = 'B';
      charArray0[1] = 'K';
      stringWriter1.write(charArray0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -107
      stringWriter2.append((CharSequence) "pG_q \"", 107, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6()  throws Throwable  {
    try {
      String string0 = "239";
      String string1 = StringEscapeUtils.escapeJavaScript("239");
      String string2 = StringEscapeUtils.escapeXml("");
      String string3 = StringEscapeUtils.escapeJava("239");
      String string4 = StringEscapeUtils.unescapeJava("239");
      String string5 = StringEscapeUtils.unescapeHtml("239");
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      StringWriter stringWriter0 = new StringWriter(0);
      StringWriter stringWriter1 = stringWriter0.append('G');
      StringWriter stringWriter2 = stringWriter1.append('G');
      StringEscapeUtils.unescapeHtml((Writer) stringWriter1, "");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null.
      StringEscapeUtils.unescapeXml((Writer) null, "z.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test52_dup2()  throws Throwable  {
    try {
      String string0 = ",p# ";
      String string1 = StringEscapeUtils.escapeJava(",p# ");
      StringWriter stringWriter0 = new StringWriter();
      String string2 = StringEscapeUtils.escapeJava_original("zDs,~O&ePl3*");
      int int0 = (-1503);
      stringWriter0.close();
      stringWriter0.write((String) null);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1503
      stringWriter0.write("z", (-1503), 50);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8_dup3()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava((String) null);
      StringWriter stringWriter0 = new StringWriter(4);
      StringWriter stringWriter1 = stringWriter0.append('1');
      stringWriter1.write(4);
      StringWriter stringWriter2 = stringWriter1.append((CharSequence) null);
      int int0 = 448;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 448
      stringWriter2.append((CharSequence) null, 4, 448);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19743()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava((String) null);
      String string1 = StringEscapeUtils.escapeJavaScript((String) null);
      String string2 = StringEscapeUtils.escapeJavaScript("g6I2zf<8B<F6[rG)");
      String string3 = StringEscapeUtils.escapeJavaScript("/P1:vGR");
      String string4 = "}[(ZQ";
      String string5 = StringEscapeUtils.unescapeJavaScript("}

public void test18978()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeHtml("<iG");
      String string1 = StringEscapeUtils.unescapeJava("<iG");
      String string2 = StringEscapeUtils.escapeJava((String) null);
      String string3 = StringEscapeUtils.escapeJavaScript((String) null);
      String string4 = StringEscapeUtils.escapeJavaScript("V_ :0(");
      String string5 = StringEscapeUtils.unescapeCsv("934");
      String string6 = StringEscapeUtils.escapeCsv("934");
      String string7 = StringEscapeUtils.unescapeCsv("<iG");
      String string8 = StringEscapeUtils.escapeJava((String) null);
      String string9 = StringEscapeUtils.escapeCsv("<iG");
      String string10 = StringEscapeUtils.escapeJavaScript("<iG");
      StringWriter stringWriter0 = null;
      stringWriter0 = new StringWriter((-3779));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18213()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava((String) null);
      String string1 = StringEscapeUtils.escapeJavaScript((String) null);
      String string2 = StringEscapeUtils.escapeJavaScript("g6I2zf<8B<F6[rG)");
      String string3 = StringEscapeUtils.escapeJavaScript("/P1:vGR");
      String string4 = StringEscapeUtils.unescapeJavaScript("}[(ZQ");
      String string5 = StringEscapeUtils.escapeJavaScript("/P1:vGR");
      String string6 = StringEscapeUtils.escapeJavaScript("}

public void test1283()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeSql("A1-O5.ccmyD3rn;5.");
      String string1 = StringEscapeUtils.escapeJava_original("");
      String string2 = StringEscapeUtils.escapeJava("A1-O5.ccmyD3rn;5.");
      String string3 = "~f.SESU fdt1\\q<K0^";
      String string4 = StringEscapeUtils.escapeJava("~f.SESU fdt1q<K0^");
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      String string5 = StringEscapeUtils.escapeJava("A1-O5.ccmyD3rn;5.");
      StringWriter stringWriter0 = new StringWriter(1261);
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) "8593");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -3695
      stringWriter1.append((CharSequence) "A1-O5.ccmyD3rn;5.", (-3695), (-3695));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2966()  throws Throwable  {
    try {
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      String string0 = StringEscapeUtils.escapeJavaScript("c0RwVD(&:3*vu_Jy,Q");
      String string1 = StringEscapeUtils.escapeJava("c0RwVD(&:3*vu_Jy,Q");
      String string2 = StringEscapeUtils.escapeJava("c0RwVD(&:3*vu_Jy,Q");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null
      StringEscapeUtils.escapeJavaScript((Writer) null, "org.apache.commons.lang.StringEscapeUtils");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8_dup4()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeSql("mu");
      String string1 = StringEscapeUtils.escapeHtml("mu");
      String string2 = StringEscapeUtils.escapeJava((String) null);
      StringWriter stringWriter0 = new StringWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 120
      stringWriter0.append((CharSequence) null, 127, 120);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup1()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("-IQ&?ZOQa:4 zMFS");
      StringWriter stringWriter0 = new StringWriter();
      String string1 = "W`8:czTmS-H";
      char[] charArray0 = new char[7];
      charArray0[0] = '2';
      charArray0[1] = 'r';
      charArray0[2] = 'g';
      charArray0[3] = '8';
      charArray0[4] = '`';
      charArray0[5] = '-';
      charArray0[6] = 'y';
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      stringWriter0.write(charArray0, 0, (-2505));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test68()  throws Throwable  {
    try {
      String string0 = null;
      String string1 = StringEscapeUtils.unescapeXml((String) null);
      String string2 = StringEscapeUtils.escapeJava((String) null);
      String string3 = StringEscapeUtils.unescapeHtml("The Writer must not be null");
      String string4 = StringEscapeUtils.unescapeXml((String) null);
      String string5 = "i`kB=}@";
      String string6 = StringEscapeUtils.unescapeCsv("i`kB=}

public void test34()  throws Throwable  {
    try {
      String string0 = "s>cJx";
      String string1 = StringEscapeUtils.escapeJava("s>cJx");
      String string2 = "\\u0";
      String string3 = StringEscapeUtils.escapeJavaScript(string2);
      String string4 = StringEscapeUtils.escapeJava_original("");
      StringWriter stringWriter0 = new StringWriter();
      stringWriter0.write("qMecZ^Lgg7FqTk8K");
      stringWriter0.write("");
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) "");
      stringWriter0.close();
      stringWriter1.flush();
      String string5 = "Fw^!rJ";
      stringWriter0.flush();
      stringWriter1.flush();
      StringWriter stringWriter2 = stringWriter0.append((CharSequence) "", 0, 0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 2916
      stringWriter1.append((CharSequence) string2, 2916, 2916);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6_dup1()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeCsv("`$Y?>L7qKmS");
      String string1 = StringEscapeUtils.unescapeJava("`$Y?>L7qKmS");
      String string2 = StringEscapeUtils.unescapeJavaScript("!cKg%4tl");
      String string3 = "]";
      String string4 = StringEscapeUtils.unescapeHtml("]");
      String string5 = StringEscapeUtils.unescapeHtml("`$Y?>L7qKmS");
      String string6 = StringEscapeUtils.escapeJava_original("[Defects4J_BugReport_Violation]");
      Writer writer0 = null;
      String string7 = "Uacute";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null
      StringEscapeUtils.escapeJavaScript((Writer) null, "Uacute");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1243()  throws Throwable  {
    try {
      String string0 = "s(.";
      String string1 = StringEscapeUtils.escapeSql("s(.");
      String string2 = StringEscapeUtils.escapeJavaScript("s(.");
      String string3 = StringEscapeUtils.escapeJava("s(.");
      String string4 = "pS70;x";
      String string5 = StringEscapeUtils.unescapeJavaScript("pS70;x");
      StringWriter stringWriter0 = new StringWriter(110);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 3087
      stringWriter0.write("s(.", 110, 2977);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14()  throws Throwable  {
    try {
      String string0 = "'";
      String string1 = StringEscapeUtils.escapeJava_original("'");
      String string2 = StringEscapeUtils.unescapeJava("'");
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) "'");
      int int0 = (-2795);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2795
      stringWriter1.write("'", (-2795), (-2686));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4274()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeXml("[Xo T9cu}^E6ozL9mt^");
      String string1 = StringEscapeUtils.escapeJava("[Xo T9cu}

public void test50()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeJava("");
      String string1 = StringEscapeUtils.unescapeJavaScript("Rho");
      String string2 = StringEscapeUtils.escapeCsv("");
      StringWriter stringWriter0 = new StringWriter();
      stringWriter0.write((-4414));
      stringWriter0.flush();
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) "Rho", 0, 0);
      StringWriter stringWriter2 = stringWriter0.append((CharSequence) "Rho", 0, 0);
      StringEscapeUtils.escapeJava((Writer) stringWriter0, "");
      String string3 = StringEscapeUtils.unescapeCsv("Rho");
      String string4 = StringEscapeUtils.escapeJava_original("0O/MBrm3/ML");
      StringEscapeUtils.escapeJavaScript((Writer) stringWriter1, "Rho");
      StringEscapeUtils.escapeXml((Writer) stringWriter1, "M4BT7I@@_7QdDZ02MlL");
      StringWriter stringWriter3 = stringWriter1.append((CharSequence) "M4BT7I@@_7QdDZ02MlL");
      char char0 = 'B';
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 117
      stringWriter3.append((CharSequence) "Rho", 117, 117);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15906()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("&+ctR`");
      String string1 = StringEscapeUtils.unescapeCsv("&+ctR`");
      StringWriter stringWriter0 = new StringWriter(114);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2339
      stringWriter0.append((CharSequence) "&+ctR`", 114, (-2225));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11085()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeCsv("|fIeuV#&)i@TP>I");
      String string1 = StringEscapeUtils.unescapeHtml("|fIeuV#&)i@TP>I");
      String string2 = StringEscapeUtils.escapeJava_original("4M]-wUL=!");
      String string3 = StringEscapeUtils.escapeJava_original("/");
      String string4 = StringEscapeUtils.unescapeCsv("t#I:6/xS8)cM.NGe");
      String string5 = StringEscapeUtils.unescapeCsv("tilde");
      String string6 = StringEscapeUtils.escapeJava((String) null);
      StringWriter stringWriter0 = new StringWriter();
      stringWriter0.close();
      StringWriter stringWriter1 = stringWriter0.append('f');
      int int0 = 10;
      int int1 = 110;
      char[] charArray0 = new char[1];
      charArray0[0] = 'f';
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      stringWriter0.write(charArray0, 10, 110);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15270()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeXml("hb}6*/LWF ");
      String string1 = StringEscapeUtils.escapeJava("#[0lCS@)g");
      String string2 = StringEscapeUtils.unescapeCsv("hb}

public void test22()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJavaScript("8746");
      String string1 = StringEscapeUtils.escapeJava("8746");
      String string2 = StringEscapeUtils.unescapeHtml("8746");
      Writer writer0 = null;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      StringEscapeUtils.escapeCsv((Writer) null, "8746");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6_dup2()  throws Throwable  {
    try {
      String string0 = "";
      String string1 = StringEscapeUtils.escapeJava("");
      StringWriter stringWriter0 = null;
      stringWriter0 = new StringWriter((-978));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test42()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJavaScript("");
      String string1 = StringEscapeUtils.unescapeJavaScript((String) null);
      String string2 = "c-atwO;hHf?xA34X\\";
      String string3 = StringEscapeUtils.escapeSql("c-atwO;hHf?xA34X");
      String string4 = StringEscapeUtils.unescapeCsv((String) null);
      String string5 = StringEscapeUtils.escapeJava("c-atwO;hHf?xA34X");
      String string6 = StringEscapeUtils.escapeHtml("");
      String string7 = StringEscapeUtils.escapeHtml("c-atwO;hHf?xA34X");
      String string8 = StringEscapeUtils.escapeCsv("'GW");
      String string9 = StringEscapeUtils.unescapeHtml("ru%.");
      String string10 = StringEscapeUtils.escapeJavaScript("");
      StringWriter stringWriter0 = new StringWriter(4009);
      stringWriter0.write(4009);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 8018
      stringWriter0.write("zeta", 4009, 4009);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16714()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("");
      String string1 = StringEscapeUtils.escapeJava(">Qg}9G$<CUhCZ *vX4");
      String string2 = StringEscapeUtils.escapeSql(">Qg}

public void test16573()  throws Throwable  {
    try {
      String string0 = "\\u00";
      String string1 = StringEscapeUtils.unescapeXml(string0);
      String string2 = StringEscapeUtils.escapeJava((String) null);
      String string3 = StringEscapeUtils.escapeJavaScript((String) null);
      String string4 = "T\\EY75~i0@%B`HMp";
      String string5 = StringEscapeUtils.escapeJava_original("TEY75~i0@%B`HMp");
      String string6 = StringEscapeUtils.escapeSql("uuml");
      StringWriter stringWriter0 = new StringWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 8
      stringWriter0.append((CharSequence) string0, 63, 8);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4382()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeJavaScript((String) null);
      String string1 = StringEscapeUtils.unescapeJavaScript((String) null);
      String string2 = StringEscapeUtils.unescapeHtml((String) null);
      String string3 = StringEscapeUtils.escapeJava((String) null);
      String string4 = StringEscapeUtils.unescapeCsv("n9G");
      String string5 = StringEscapeUtils.escapeJavaScript("172");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null
      StringEscapeUtils.escapeJavaScript((Writer) null, (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test957()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava((String) null);
      String string1 = StringEscapeUtils.unescapeHtml("");
      String string2 = StringEscapeUtils.unescapeXml("k\"T)#2q_");
      StringWriter stringWriter0 = new StringWriter();
      StringEscapeUtils.unescapeXml((Writer) stringWriter0, "/pgv%G(8h1");
      StringEscapeUtils.unescapeCsv((Writer) stringWriter0, "338");
      Writer writer0 = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null.
      StringEscapeUtils.escapeXml((Writer) null, "338");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test44_dup1()  throws Throwable  {
    try {
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      String string0 = StringEscapeUtils.unescapeXml(";Ma?)9cTh(3ng(tw5");
      String string1 = StringEscapeUtils.unescapeXml("me6~94lzj0");
      String string2 = StringEscapeUtils.unescapeJava("KRJ'X+r_.o");
      String string3 = StringEscapeUtils.escapeJavaScript("''");
      String string4 = StringEscapeUtils.unescapeHtml("''");
      StringWriter stringWriter0 = new StringWriter(3);
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) "''");
      stringWriter1.write("KRJ'X+r_.o", 3, 3);
      StringEscapeUtils.escapeCsv((Writer) stringWriter0, "");
      StringEscapeUtils.escapeJavaScript((Writer) stringWriter0, "S8-eiR[g:-z*oUYMm");
      String string5 = StringEscapeUtils.unescapeCsv((String) null);
      String string6 = StringEscapeUtils.escapeCsv("");
      StringEscapeUtils.unescapeJava((Writer) stringWriter1, "kq");
      String string7 = StringEscapeUtils.escapeJava_original((String) null);
      String string8 = "M`";
      String string9 = StringEscapeUtils.unescapeCsv("M`");
      StringEscapeUtils.escapeXml((Writer) stringWriter0, "kq");
      String string10 = StringEscapeUtils.escapeHtml("me6~94lzj0");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -821
      stringWriter0.append((CharSequence) null, (-821), 1331);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22_dup1()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeCsv("GpIvb");
      String string1 = StringEscapeUtils.unescapeJavaScript("FxSEr%a%226'C3^L9bO");
      String string2 = StringEscapeUtils.unescapeCsv("FxSEr%a%226'C3^L9bO");
      String string3 = "spades";
      String string4 = StringEscapeUtils.unescapeCsv("spades");
      String string5 = StringEscapeUtils.escapeJava("FxSEr%a%226'C3^L9bO");
      String string6 = StringEscapeUtils.unescapeCsv("GpIvb");
      int int0 = (-1238);
      StringWriter stringWriter0 = null;
      stringWriter0 = new StringWriter((-1238));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup2()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      String string0 = "defects4j.instrumentation.enabled";
      String string1 = StringEscapeUtils.escapeJava("defects4j.instrumentation.enabled");
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) "defects4j.instrumentation.enabled");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -4506
      stringWriter0.append((CharSequence) "defects4j.instrumentation.enabled", (-4506), (-1712));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1769()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("^");
      String string1 = StringEscapeUtils.escapeJavaScript("");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null
      StringEscapeUtils.escapeJavaScript((Writer) null, "The Writer must not be null");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18()  throws Throwable  {
    try {
      String string0 = "\\u00";
      String string1 = StringEscapeUtils.escapeJava(string0);
      StringWriter stringWriter0 = new StringWriter();
      int int0 = (-5946);
      int int1 = 0;
      int int2 = 0;
      stringWriter0.write("\\u00", 0, 0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -5946
      stringWriter0.append((CharSequence) string0, (-5946), 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4_dup1()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava((String) null);
      StringWriter stringWriter0 = new StringWriter();
      String string1 = "";
      StringEscapeUtils.unescapeJava((Writer) stringWriter0, "");
      StringWriter stringWriter1 = stringWriter0.append('P');
      char[] charArray0 = new char[5];
      charArray0[0] = 'P';
      String string2 = null;
      stringWriter0.write((String) null);
      charArray0[1] = 'P';
      charArray0[2] = 'P';
      charArray0[3] = 'P';
      charArray0[4] = 'P';
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      stringWriter1.write(charArray0, 0, 123);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test64()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeHtml("");
      String string1 = StringEscapeUtils.escapeJava_original("");
      String string2 = StringEscapeUtils.escapeJava("");
      String string3 = null;
      String string4 = StringEscapeUtils.escapeJavaScript((String) null);
      StringWriter stringWriter0 = new StringWriter();
      int int0 = 4095;
      char[] charArray0 = new char[7];
      charArray0[0] = ')';
      charArray0[1] = '!';
      charArray0[2] = '_';
      charArray0[3] = 'U';
      charArray0[4] = 'f';
      charArray0[5] = 'Q';
      charArray0[6] = '!';
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      stringWriter0.write(charArray0, (-686), 1508);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8_dup5()  throws Throwable  {
    try {
      String string0 = "2@loqz'Bw8y]TD(";
      String string1 = StringEscapeUtils.escapeJava("2@loqz'Bw8y]TD(");
      StringWriter stringWriter0 = new StringWriter(0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 1266
      stringWriter0.append((CharSequence) "2@loqz'Bw8y]TD(", 0, 1266);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4_dup2()  throws Throwable  {
    try {
      String string0 = "sup3";
      String string1 = StringEscapeUtils.unescapeJava("sup3");
      String string2 = StringEscapeUtils.escapeJava_original("sup3");
      int int0 = (-715);
      StringWriter stringWriter0 = null;
      stringWriter0 = new StringWriter((-715));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test327()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeJava("to}H-F~");
      String string1 = StringEscapeUtils.escapeJava_original("B:LNL/4MQ|a+");
      String string2 = "_&eNy#0;)/wAnfU";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null
      StringEscapeUtils.unescapeJavaScript((Writer) null, "_&eNy#0;)/wAnfU");
    }

public void test26()  throws Throwable  {
    try {
      String string0 = "";
      String string1 = StringEscapeUtils.escapeJavaScript("");
      String string2 = StringEscapeUtils.escapeCsv("");
      String string3 = StringEscapeUtils.unescapeCsv("");
      String string4 = "U{Yuj$xDM=)L";
      String string5 = StringEscapeUtils.escapeXml("U{Yuj$xDM=)L");
      String string6 = StringEscapeUtils.escapeXml("int");
      int int0 = (-383);
      StringWriter stringWriter0 = null;
      stringWriter0 = new StringWriter((-383));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test10()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeJava("to}H-F~");
      String string1 = StringEscapeUtils.escapeJava_original("_|:{jwb64!HgR'$}");
      String string2 = "_&eNy#0;)/wAnfU";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null
      StringEscapeUtils.unescapeJavaScript((Writer) null, "_&eNy#0;)/wAnfU");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test10()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeJava("to}H-F~");
      String string1 = StringEscapeUtils.escapeJava_original("_|:{jwb64!HgR'$}");
      String string2 = "_&eNy#0;)/wAnfU";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null
      StringEscapeUtils.unescapeJavaScript((Writer) null, "_&eNy#0;)/wAnfU");
    }

public void test569()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeCsv("");
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      String string1 = StringEscapeUtils.escapeJava("BVc.d?q `:*");
      String string2 = StringEscapeUtils.escapeSql("x+Zu@efW~EA1#");
      StringEscapeUtils stringEscapeUtils1 = new StringEscapeUtils();
      String string3 = StringEscapeUtils.unescapeJavaScript("BVc.d?q `:*");
      String string4 = StringEscapeUtils.unescapeXml("BVc.d?q `:*");
      String string5 = StringEscapeUtils.escapeJava("BVc.d?q `:*");
      StringWriter stringWriter0 = null;
      stringWriter0 = new StringWriter((-810));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test60()  throws Throwable  {
    try {
      String string0 = "'";
      String string1 = StringEscapeUtils.escapeSql("'");
      String string2 = StringEscapeUtils.escapeJava("''");
      String string3 = StringEscapeUtils.escapeJava("[Defects4J_BugReport_Violation]");
      StringWriter stringWriter0 = new StringWriter(49);
      String string4 = StringEscapeUtils.unescapeXml("Jd.T21+V");
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) "Jd.T21+V");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 49
      stringWriter1.append((CharSequence) "'", 1680, 49);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34_dup1()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter();
      StringEscapeUtils.escapeJava((Writer) stringWriter0, "oline");
      String string0 = "j;";
      String string1 = StringEscapeUtils.escapeCsv("j;");
      String string2 = StringEscapeUtils.escapeHtml("oline");
      int int0 = 660;
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 660
      stringWriter0.append((CharSequence) "j;", 660, 660);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1053()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("E");
      String string1 = StringEscapeUtils.unescapeCsv("atilde");
      int int0 = 116;
      StringWriter stringWriter0 = new StringWriter(116);
      String string2 = "";
      stringWriter0.write("");
      char[] charArray0 = new char[2];
      charArray0[0] = 'D';
      charArray0[1] = 'j';
      stringWriter0.write(charArray0);
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) null);
      StringEscapeUtils.unescapeCsv((Writer) stringWriter1, "The Writer must not be null.");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null
      StringEscapeUtils.escapeJavaScript((Writer) null, "[Defects4J_BugReport_Violation]");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test66_dup1()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeSql("defects4j.instrumentation.enabled");
      String string1 = "FXO9(j~4e`X=FO\\B";
      String string2 = StringEscapeUtils.unescapeJavaScript("FXO9(j~4e`X=FOB");
      String string3 = StringEscapeUtils.escapeJava_original("FXO9(j~4e`X=FOB");
      Writer writer0 = null;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      StringEscapeUtils.escapeCsv((Writer) null, "W{J[*oD!>gd6;");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test6()  throws Throwable  {
    try {
      String string0 = " qpS";
      String string1 = StringEscapeUtils.escapeJava(" qpS");
      Writer writer0 = null;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      StringEscapeUtils.escapeCsv((Writer) null, " qpS");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test6_dup3()  throws Throwable  {
    try {
      String string0 = " qpS";
      String string1 = StringEscapeUtils.escapeJava(" qpS");
      Writer writer0 = null;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      StringEscapeUtils.escapeCsv((Writer) null, " qpS");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14619()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeCsv((String) null);
      String string1 = StringEscapeUtils.escapeHtml("<}RPi+xVWtY]^ABa!X5");
      String string2 = StringEscapeUtils.escapeJava("&lt;}

public void test14572()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeCsv((String) null);
      String string1 = StringEscapeUtils.escapeHtml((String) null);
      String string2 = StringEscapeUtils.escapeJava((String) null);
      StringWriter stringWriter0 = new StringWriter(109);
      StringEscapeUtils.unescapeJavaScript((Writer) stringWriter0, "");
      stringWriter0.write(2577);
      String string3 = StringEscapeUtils.escapeHtml("H");
      StringEscapeUtils.escapeJavaScript((Writer) stringWriter0, " ");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 3362
      stringWriter0.write("aL6j*nwRt3F50", 109, 3253);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14594()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeHtml((String) null);
      String string1 = StringEscapeUtils.escapeJava((String) null);
      String string2 = StringEscapeUtils.escapeJava((String) null);
      String string3 = StringEscapeUtils.escapeXml((String) null);
      StringWriter stringWriter0 = new StringWriter();
      String string4 = StringEscapeUtils.escapeJava("");
      StringWriter stringWriter1 = new StringWriter();
      StringWriter stringWriter2 = stringWriter1.append((CharSequence) null);
      stringWriter1.close();
      stringWriter1.write(1826);
      StringEscapeUtils.escapeXml((Writer) stringWriter1, (String) null);
      String string5 = StringEscapeUtils.escapeCsv((String) null);
      String string6 = StringEscapeUtils.escapeJavaScript("?cDNUM2dp8./UFU(H");
      String string7 = StringEscapeUtils.escapeJava_original("Search and Replace array lengths don't match: ");
      StringWriter stringWriter3 = stringWriter0.append('(');
      stringWriter3.flush();
      StringEscapeUtils.unescapeXml((Writer) stringWriter3, "?cDNUM2dp8./UFU(H");
      stringWriter1.write(1);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2878
      stringWriter0.append((CharSequence) null, 1826, (-1052));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10842()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeHtml((String) null);
      String string1 = StringEscapeUtils.escapeJava((String) null);
      String string2 = StringEscapeUtils.escapeJava((String) null);
      String string3 = StringEscapeUtils.escapeXml((String) null);
      StringWriter stringWriter0 = new StringWriter();
      String string4 = StringEscapeUtils.escapeJava("");
      StringWriter stringWriter1 = new StringWriter();
      StringWriter stringWriter2 = stringWriter1.append((CharSequence) null);
      stringWriter1.close();
      stringWriter1.write(1826);
      StringEscapeUtils.escapeXml((Writer) stringWriter1, (String) null);
      String string5 = StringEscapeUtils.escapeCsv((String) null);
      String string6 = StringEscapeUtils.escapeJavaScript("?cDNUM2dp8./UFU(H");
      String string7 = StringEscapeUtils.escapeJava_original("Search and Replace array lengths don't match: ");
      StringWriter stringWriter3 = stringWriter0.append('(');
      stringWriter3.flush();
      StringEscapeUtils.unescapeXml((Writer) stringWriter3, "?cDNUM2dp8./UFU(H");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2878
      stringWriter0.append((CharSequence) null, 1826, (-1052));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13146()  throws Throwable  {
    try {
      String string0 = "defects4j.instrumentation.enabled";
      String string1 = StringEscapeUtils.escapeJava("defects4j.instrumentation.enabled");
      String string2 = StringEscapeUtils.escapeJava("defects4j.instrumentation.enabled");
      StringWriter stringWriter0 = new StringWriter();
      char char0 = '\\';
      stringWriter0.write((-3155));
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -3155
      stringWriter0.write("defects4j.instrumentation.enabled", (-3155), (-3155));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6207()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeCsv((String) null);
      String string1 = StringEscapeUtils.escapeHtml("<}RPi+xVWtY]^ABa!X5");
      String string2 = StringEscapeUtils.escapeJava("&lt;}

public void test96()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("r'WE=6>|8PU66]e2");
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) "r'WE=6>|8PU66]e2");
      StringEscapeUtils.unescapeJavaScript((Writer) stringWriter1, (String) null);
      StringWriter stringWriter2 = new StringWriter();
      StringWriter stringWriter3 = stringWriter2.append('N');
      stringWriter3.flush();
      stringWriter3.flush();
      stringWriter3.write(2688);
      stringWriter2.flush();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -2042
      stringWriter2.append((CharSequence) "r'WE=6>|8PU66]e2", (-2042), 92);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14_dup1()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeJava("8465");
      String string1 = StringEscapeUtils.escapeXml("}W3KHeqYXfT(");
      String string2 = StringEscapeUtils.escapeJavaScript("V7|'");
      String string3 = StringEscapeUtils.unescapeHtml("8465");
      String string4 = StringEscapeUtils.escapeSql("V7|'");
      String string5 = StringEscapeUtils.unescapeJavaScript("}

public void test6_dup4()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava("");
      int int0 = (-618);
      StringWriter stringWriter0 = null;
      stringWriter0 = new StringWriter((-618));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4_dup3()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava((String) null);
      String string1 = "";
      String string2 = StringEscapeUtils.escapeHtml("");
      String string3 = "5d<@";
      String string4 = StringEscapeUtils.escapeSql("5d<@");
      String string5 = "shy";
      String string6 = StringEscapeUtils.unescapeHtml("shy");
      int int0 = (-802);
      StringWriter stringWriter0 = null;
      stringWriter0 = new StringWriter((-802));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test40_dup2()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter(0);
      String string0 = StringEscapeUtils.escapeCsv("");
      stringWriter0.close();
      stringWriter0.write("");
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) "");
      StringEscapeUtils.escapeCsv((Writer) stringWriter1, "");
      StringEscapeUtils.escapeJavaScript((Writer) stringWriter0, "X,1)>m}/hyYFMY");
      StringEscapeUtils.unescapeHtml((Writer) stringWriter1, "CQm*w!>a4th.q[9t");
      String string1 = StringEscapeUtils.escapeCsv("CQm*w!>a4th.q[9t");
      String string2 = StringEscapeUtils.unescapeJava("CQm*w!>a4th.q[9t");
      char[] charArray0 = new char[4];
      charArray0[0] = 'Y';
      charArray0[1] = '~';
      charArray0[2] = '!';
      charArray0[3] = '';
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      stringWriter0.write(charArray0, (-4257), 0);
    }

public void test28_dup2()  throws Throwable  {
    try {
      String string0 = "";
      String string1 = StringEscapeUtils.escapeCsv("");
      String string2 = StringEscapeUtils.escapeCsv("");
      String string3 = StringEscapeUtils.escapeXml("");
      String string4 = StringEscapeUtils.escapeCsv("");
      String string5 = StringEscapeUtils.unescapeXml("");
      String string6 = StringEscapeUtils.escapeHtml("");
      String string7 = StringEscapeUtils.unescapeCsv("eacute");
      String string8 = StringEscapeUtils.unescapeXml("eacute");
      String string9 = StringEscapeUtils.unescapeCsv("");
      StringWriter stringWriter0 = new StringWriter();
      StringEscapeUtils.escapeJava((Writer) stringWriter0, "%O");
      StringEscapeUtils.unescapeJava((Writer) stringWriter0, (String) null);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      stringWriter0.write((String) null, 0, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18_dup1()  throws Throwable  {
    try {
      String string0 = "";
      String string1 = StringEscapeUtils.unescapeHtml("");
      String string2 = StringEscapeUtils.unescapeJavaScript("");
      String string3 = StringEscapeUtils.escapeJavaScript("");
      String string4 = StringEscapeUtils.unescapeJava("");
      String string5 = StringEscapeUtils.unescapeXml("");
      String string6 = StringEscapeUtils.unescapeJava((String) null);
      String string7 = "mdash";
      String string8 = StringEscapeUtils.escapeJava_original("mdash");
      StringWriter stringWriter0 = new StringWriter(2035);
      stringWriter0.close();
      stringWriter0.write("");
      stringWriter0.flush();
      StringEscapeUtils.escapeJava((Writer) stringWriter0, "");
      StringEscapeUtils.unescapeXml((Writer) stringWriter0, (String) null);
      String string9 = "'";
      stringWriter0.flush();
      String string10 = "";
      int int0 = 103;
      int int1 = 15;
      char[] charArray0 = new char[5];
      charArray0[0] = '?';
      charArray0[1] = 'm';
      charArray0[2] = 'c';
      charArray0[3] = '>';
      charArray0[4] = ')';
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      stringWriter0.write(charArray0, 103, 15);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4_dup4()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeXml("k~+z:");
      String string1 = "F2|a:/|xR#+^F8R";
      String string2 = StringEscapeUtils.unescapeHtml("F2|a:/|xR#+^F8R");
      String string3 = StringEscapeUtils.escapeJava("=Y8uZ3^l&*1Fy");
      StringWriter stringWriter0 = null;
      stringWriter0 = new StringWriter((-363));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18854()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeJava((String) null);
      String string1 = StringEscapeUtils.escapeJavaScript("");
      StringWriter stringWriter0 = new StringWriter(1954);
      String string2 = "Y\":^:8";
      StringEscapeUtils.escapeJava((Writer) stringWriter0, "Y\":^:8");
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 1954
      stringWriter0.append((CharSequence) "Y\":^:8", 99, 1954);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test368()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeXml("m?D@HM)Hy kKgJfk'SA");
      String string1 = StringEscapeUtils.escapeJava("m?D@HM)Hy kKgJfk'SA");
      String string2 = StringEscapeUtils.escapeCsv("m?D@HM)Hy kKgJfk'SA");
      String string3 = StringEscapeUtils.escapeHtml("m?D@HM)Hy kKgJfk'SA");
      String string4 = StringEscapeUtils.unescapeHtml("m';");
      String string5 = StringEscapeUtils.unescapeJavaScript("m?D@HM)Hy kKgJfk'SA");
      String string6 = StringEscapeUtils.unescapeJava("q3)#d_bwJ");
      StringWriter stringWriter0 = new StringWriter(1872);
      stringWriter0.write("m';");
      char[] charArray0 = new char[8];
      charArray0[0] = '8';
      charArray0[1] = 'A';
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      stringWriter0.write(charArray0, 1872, 34);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test62()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.escapeXml("]%(qhXv&d%K[F43");
      String string1 = StringEscapeUtils.escapeJava_original("]%(qhXv&d%K[F43");
      String string2 = StringEscapeUtils.escapeJava("]%(qhXv&d%K[F43");
      String string3 = StringEscapeUtils.unescapeJava("]%(qhXv&amp;d%K[F43");
      StringWriter stringWriter0 = new StringWriter();
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 75
      stringWriter0.append((CharSequence) "]%(qhXv&d%K[F43", 75, 75);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12_dup1()  throws Throwable  {
    try {
      String string0 = StringEscapeUtils.unescapeXml("m?D@HM)Hy kKgJfk'SA");
      String string1 = StringEscapeUtils.escapeJava((String) null);
      String string2 = StringEscapeUtils.escapeCsv((String) null);
      String string3 = StringEscapeUtils.escapeHtml((String) null);
      String string4 = StringEscapeUtils.unescapeHtml("m';");
      String string5 = StringEscapeUtils.unescapeJavaScript((String) null);
      String string6 = StringEscapeUtils.unescapeJava("q3)#d_bwJ");
      StringWriter stringWriter0 = new StringWriter(1872);
      stringWriter0.write("m';");
      char[] charArray0 = new char[8];
      charArray0[0] = '8';
      charArray0[1] = 'A';
      charArray0[2] = 'B';
      charArray0[3] = 's';
      charArray0[4] = '{';
      charArray0[5] = 'N';
      charArray0[6] = '$';
      charArray0[7] = 'x';
      // Undeclared exception: java.lang.IndexOutOfBoundsException
      // no message in exception (getMessage() returned null)
      stringWriter0.write(charArray0, 1872, 1872);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test601()  throws Throwable  {
    try {
      String string0 = "'S=?QK1>B";
      StringWriter stringWriter0 = new StringWriter();
      StringWriter stringWriter1 = stringWriter0.append('=');
      stringWriter1.flush();
      int int0 = 0;
      StringWriter stringWriter2 = new StringWriter();
      String string1 = StringEscapeUtils.escapeJava("'S=?QK1>B");
      StringWriter stringWriter3 = stringWriter1.append('=');
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      stringWriter1.write((char[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test96_dup1()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter(0);
      String string0 = "";
      String string1 = StringEscapeUtils.unescapeCsv("");
      CharBuffer charBuffer0 = CharBuffer.wrap((CharSequence) "");
      StringWriter stringWriter1 = stringWriter0.append((CharSequence) charBuffer0, 0, 0);
      StringEscapeUtils.escapeJava((Writer) stringWriter1, "");
      // Undeclared exception: java.nio.ReadOnlyBufferException
      // no message in exception (getMessage() returned null)
      charBuffer0.put('Z');
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test74()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter(3740);
      StringWriter stringWriter1 = stringWriter0.append(' ');
      String string0 = StringEscapeUtils.escapeJava("prime");
      StringWriter stringWriter2 = stringWriter1.append(' ');
      stringWriter0.flush();
      StringWriter stringWriter3 = stringWriter0.append((CharSequence) "prime");
      stringWriter0.write(0);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: -1742
      stringWriter0.append((CharSequence) null, (-1742), 1364);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1535()  throws Throwable  {
    try {
      StringWriter stringWriter0 = new StringWriter(0);
      stringWriter0.write(",7,w[q0f5_");
      String string0 = StringEscapeUtils.escapeJava((String) null);
      StringWriter stringWriter1 = new StringWriter();
      String string1 = StringEscapeUtils.escapeHtml("-gN_j");
      String string2 = StringEscapeUtils.escapeJavaScript("/9S6D8h^4#opJ");
      StringEscapeUtils.escapeJavaScript((Writer) stringWriter0, "-gN_j");
      String string3 = "";
      String string4 = StringEscapeUtils.escapeJava("");
      StringEscapeUtils stringEscapeUtils0 = new StringEscapeUtils();
      StringEscapeUtils.escapeJavaScript((Writer) stringWriter1, (String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Writer must not be null.
      StringEscapeUtils.escapeXml((Writer) null, (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test731()  throws Throwable  {
    try {
      String string0 = "\\u000";
      String string1 = StringEscapeUtils.unescapeCsv(string0);
      String string2 = StringEscapeUtils.escapeJava(string0);
      String string3 = StringEscapeUtils.escapeJava_original("\\u000");
      StringWriter stringWriter0 = new StringWriter(0);
      StringWriter stringWriter1 = stringWriter0.append('0');
      String string4 = null;
      stringWriter1.write("\\\\u000");
      StringEscapeUtils.escapeCsv((Writer) stringWriter1, (String) null);
      StringWriter stringWriter2 = stringWriter0.append((CharSequence) string1, 0, 0);
      stringWriter1.write(0);
      stringWriter0.write("", 0, 0);
      StringEscapeUtils.unescapeXml((Writer) stringWriter0, "Auml");
      String string5 = StringEscapeUtils.escapeJava((String) null);
      StringEscapeUtils.unescapeXml((Writer) stringWriter0, "");
      StringEscapeUtils.unescapeJavaScript((Writer) stringWriter1, "\\\\u000");
      String string6 = StringEscapeUtils.escapeJavaScript("");
      StringWriter stringWriter3 = stringWriter0.append((CharSequence) "Auml");
      StringEscapeUtils.escapeXml((Writer) stringWriter1, (String) null);
      // Undeclared exception: java.lang.StringIndexOutOfBoundsException
      // String index out of range: 379
      stringWriter1.append((CharSequence) null, 0, 379);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}