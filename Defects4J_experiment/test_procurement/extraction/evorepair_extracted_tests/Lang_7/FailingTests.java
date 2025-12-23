// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.lang.System;
import java.math.BigDecimal;
import java.math.BigInteger;
import org.apache.commons.lang3.math.NumberUtils;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class FailingTests {

public void test25514()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // U7`]7FirVpD is not a valid number.
      NumberUtils.createNumber("U7`]7FirVpD");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test23403()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // 'f is not a valid number.
      NumberUtils.createNumber("'f");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19897()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // >,6nI8&yr#CsYpA]F is not a valid number.
      NumberUtils.createNumber(">,6nI8&yr#CsYpA]F");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25237()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // Array cannot be empty. is not a valid number.
      NumberUtils.createNumber("Array cannot be empty.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25006()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // 0De.ects4J_BugReport_Violation] is not a valid number.
      NumberUtils.createNumber("0De.ects4J_BugReport_Violation]");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21730()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // defects4j.instrumentation.enabled is not a valid number.
      NumberUtils.createNumber("defects4j.instrumentation.enabled");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25667()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      NumberUtils.createNumber("---0x(?: s|[s&&g^ ]])s*");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24567()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-sZ\"
      NumberUtils.createNumber("-0XsZ");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19850()  throws Throwable  {
    try {
      String string0 = null;
      Integer integer0 = NumberUtils.createInteger((String) null);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"{1b]w0gqsvkfwRL\"
      NumberUtils.createNumber("0X{1b]w0gqsvkfwRL");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test16909()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-B*AKeRm8\"
      NumberUtils.createNumber("-0xB*AKeRm8");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test25749()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // }4ICYLx?<^i'w,s is not a valid number.
      NumberUtils.createNumber_orig("}4ICYLx?<^i'w,s");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16909()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-B*AKeRm8\"
      NumberUtils.createNumber("-0xB*AKeRm8");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25706()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // -e-0x(w s|[?&&g^ ]])s* is not a valid number.
      NumberUtils.createNumber("-e-0x(w s|[?&&g^ ]])s*");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25356()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // >,enI8&yr#CsYpC]F is not a valid number.
      NumberUtils.createNumber(">,enI8&yr#CsYpC]F");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20415()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // ef is not a valid number.
      NumberUtils.createNumber("ef");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25734()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // Strings must not benull is not a valid number.
      NumberUtils.createNumber("Strings must not benull");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test23693()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // 0C6tOC{.RkE@bN:Np is not a valid number.
      NumberUtils.createNumber("0C6tOC{.RkE@bN:Np");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test22828()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // [D is not a valid number.
      NumberUtils.createNumber_orig("[D");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test23762()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("!-S!ei]79");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test23077()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("- uy!ztWnE7bfA89");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test25721()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("zX+'6ew9");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test25645()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("- uy!ztWnE7bfA89");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test24699()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("Minimum abbreviation width is 4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test23490()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // /- is not a valid number.
      NumberUtils.createNumber("/-");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test24192()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // Aborting to protect against StackOverflowError - output of one loop is the input of another is not a valid number.
      NumberUtils.createNumber("Aborting to protect against StackOverflowError - output of one loop is the input of another");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test25300()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("X5!,2.A~e8");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test10288()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat("94");
      Number number0 = NumberUtils.createNumber("94");
      byte byte0 = NumberUtils.toByte("94");
      // Declared exception: java.lang.NumberFormatException
      // org.apache.commons.lang3.math.NumberUtils is not a valid number.
      NumberUtils.createNumber("org.apache.commons.lang3.math.NumberUtils");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test15835()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // +q.44h!&\"<eD:dk: is not a valid number.
      NumberUtils.createNumber("+q.44h!&\"<eD:dk:");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test25238()  throws Throwable  {
    try {
      String string0 = "%0xThe Array must not be nuYl";
      // Declared exception: java.lang.NumberFormatException
      // %0xThe Array must not be nuYl is not a valid number.
      NumberUtils.createNumber("%0xThe Array must not be nuYl");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test21710()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // EEE8$j5hQGuXX>; is not a valid number.
      NumberUtils.createNumber("EEE8$j5hQGuXX>;");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test25720()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // [D is not a valid number.
      NumberUtils.createNumber("[D");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test22959()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // Illegal embedded sign character
      NumberUtils.createNumber("/-=1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test25735()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // .NzOE%d is not a valid number.
      NumberUtils.createNumber(".NzOE%d");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test21315()  throws Throwable  {
    try {
      String string0 = "/-=1";
      // Declared exception: java.lang.NumberFormatException
      // Illegal embedded sign character
      NumberUtils.createNumber_orig("/-=1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test7667()  throws Throwable  {
    try {
      long long0 = (-37L);
      long long1 = NumberUtils.max(1055L, (-5522L), (-37L));
      String string0 = ".T-Z_0Q3'BT}bl";
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"T|#2bR^\"
      NumberUtils.createNumber("T|#2bR^PF HP\"*v6");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test21173()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // X!.Ae is not a valid number.
      NumberUtils.createNumber("X!.Ae");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test25566()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("...");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test19569()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("-.?..");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test25424()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // \"7>]7FirVpD is not a valid number.
      NumberUtils.createNumber("\"7>]7FirVpD");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test20136()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // D is not a valid number.
      NumberUtils.createNumber("D");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5436()  throws Throwable  {
    try {
      String string0 = "jsBx'HXZqe";
      // Declared exception: java.lang.NumberFormatException
      // jsBx'HXZqe is not a valid number.
      NumberUtils.createNumber("jsBx'HXZqe");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5029()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber_orig("--");
      // Undeclared exception: java.lang.NumberFormatException
      // For input string: \"--\"
      NumberUtils.createDouble("--");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5006()  throws Throwable  {
    try {
      Number number0 = NumberUtils.createNumber((String) null);
      String string0 = "X5!,2.A~e8";
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("X5!,2.A~e8");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3961()  throws Throwable  {
    try {
      Byte byte0 = new Byte((byte)74);
      int int0 = NumberUtils.toInt("jF{G<wWlELnZ8G}9", (int) (byte)74);
      int int1 = NumberUtils.toInt("jF{G<wWlELnZ8G}9");
      Byte byte1 = new Byte((byte)48);
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("jF{G<wWlELnZ8G}9");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test6752()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("B*AKeRm8");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3402()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber_orig("...");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2984()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat("w;~o!/");
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-\"
      NumberUtils.createNumber("-0x");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2539()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat("94");
      float float1 = NumberUtils.max((-2383.0F), 362.5F, 1162.66F);
      boolean boolean0 = NumberUtils.isNumber("94");
      NumberUtils numberUtils0 = new NumberUtils();
      // Declared exception: java.lang.NumberFormatException
      // Illegal embedded sign character
      NumberUtils.createNumber_orig("/-=7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2487()  throws Throwable  {
    try {
      short short0 = NumberUtils.min((short)527, (short)527, (short)2375);
      float float0 = NumberUtils.max((float) 3023, (float) 3023, (float) 47L);
      byte byte0 = NumberUtils.toByte("qh*g]#CMK1>p@S1\":", (byte)10);
      // Declared exception: java.lang.NumberFormatException
      // U7}vvkFpD is not a valid number.
      NumberUtils.createNumber_orig("U7}vvkFpD");
    }

public void test23762()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("!-S!ei]79");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25645()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("- uy!ztWnE7bfA89");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24699()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("Minimum abbreviation width is 4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test23490()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // /- is not a valid number.
      NumberUtils.createNumber("/-");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24192()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // Aborting to protect against StackOverflowError - output of one loop is the input of another is not a valid number.
      NumberUtils.createNumber("Aborting to protect against StackOverflowError - output of one loop is the input of another");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25300()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("X5!,2.A~e8");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10288()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat("94");
      Number number0 = NumberUtils.createNumber("94");
      byte byte0 = NumberUtils.toByte("94");
      // Declared exception: java.lang.NumberFormatException
      // org.apache.commons.lang3.math.NumberUtils is not a valid number.
      NumberUtils.createNumber("org.apache.commons.lang3.math.NumberUtils");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15835()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // +q.44h!&\"<eD:dk: is not a valid number.
      NumberUtils.createNumber("+q.44h!&\"<eD:dk:");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25238()  throws Throwable  {
    try {
      String string0 = "%0xThe Array must not be nuYl";
      // Declared exception: java.lang.NumberFormatException
      // %0xThe Array must not be nuYl is not a valid number.
      NumberUtils.createNumber("%0xThe Array must not be nuYl");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21710()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // EEE8$j5hQGuXX>; is not a valid number.
      NumberUtils.createNumber("EEE8$j5hQGuXX>;");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25720()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // [D is not a valid number.
      NumberUtils.createNumber("[D");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22959()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // Illegal embedded sign character
      NumberUtils.createNumber("/-=1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25735()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // .NzOE%d is not a valid number.
      NumberUtils.createNumber(".NzOE%d");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7667()  throws Throwable  {
    try {
      long long0 = (-37L);
      long long1 = NumberUtils.max(1055L, (-5522L), (-37L));
      String string0 = ".T-Z_0Q3'BT}bl";
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"T|#2bR^\"
      NumberUtils.createNumber("T|#2bR^PF HP\"*v6");
    }

public void test21173()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // X!.Ae is not a valid number.
      NumberUtils.createNumber("X!.Ae");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25566()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("...");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19569()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("-.?..");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25424()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // \"7>]7FirVpD is not a valid number.
      NumberUtils.createNumber("\"7>]7FirVpD");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20136()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // D is not a valid number.
      NumberUtils.createNumber("D");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5436()  throws Throwable  {
    try {
      String string0 = "jsBx'HXZqe";
      // Declared exception: java.lang.NumberFormatException
      // jsBx'HXZqe is not a valid number.
      NumberUtils.createNumber("jsBx'HXZqe");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3961()  throws Throwable  {
    try {
      Byte byte0 = new Byte((byte)74);
      int int0 = NumberUtils.toInt("jF{G<wWlELnZ8G}9", (int) (byte)74);
      int int1 = NumberUtils.toInt("jF{G<wWlELnZ8G}9");
      Byte byte1 = new Byte((byte)48);
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("jF{G<wWlELnZ8G}9");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6752()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("B*AKeRm8");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2984()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat("w;~o!/");
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-\"
      NumberUtils.createNumber("-0x");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2038()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isDigits("<F");
      int int0 = new Integer((-709));
      Integer integer0 = new Integer((-709));
      // Declared exception: java.lang.NumberFormatException
      // <F is not a valid number.
      NumberUtils.createNumber("<F");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1778()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isDigits("!8wSV=(GLMW^");
      boolean boolean1 = NumberUtils.isDigits("!8wSV=(GLMW^");
      long long0 = 925L;
      long long1 = NumberUtils.max(925L, 925L, 925L);
      byte byte0 = (byte)61;
      Byte byte1 = new Byte((byte)61);
      double[] doubleArray0 = new double[3];
      doubleArray0[2] = (double) (byte)byte1;
      double double0 = NumberUtils.min(doubleArray0);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"\"
      NumberUtils.createNumber("0x");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1588()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isDigits("!8wSV=(GLMW^");
      boolean boolean1 = NumberUtils.isDigits("!8wSV=(GLMW^");
      long long0 = NumberUtils.max(925L, 925L, 925L);
      Byte byte0 = new Byte((byte)61);
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = (double) (byte)byte0;
      doubleArray0[1] = (double) (byte)byte0;
      doubleArray0[2] = (double) (byte)byte0;
      float float0 = NumberUtils.toFloat("!8wSV=(GLMW^");
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-.K?cKsFFA_`+\"
      NumberUtils.createNumber("-0X.K?cKsFFA_`+");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1296()  throws Throwable  {
    try {
      byte byte0 = (byte)1;
      byte byte1 = (byte) (-113);
      int int0 = NumberUtils.min((int) (byte)1, (-1163), (int) (byte) (-113));
      String string0 = ".K?cKsFFA_`+";
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"|}>b$m91\"
      NumberUtils.createNumber("|}

public void test5204()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // Illegal embedded sign character
      NumberUtils.createNumber(" 2~y;:]+:[F^u6n-U7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1261()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat("94");
      Number number0 = NumberUtils.createNumber((String) null);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"!A]FN&!/;\"
      NumberUtils.createNumber("0X!A]FN&!/;");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test559()  throws Throwable  {
    try {
      long[] longArray0 = new long[7];
      longArray0[0] = 1660L;
      float float0 = NumberUtils.toFloat("S?6cY16YXZ");
      // Declared exception: java.lang.NumberFormatException
      // !A]FN&!/; is not a valid number.
      NumberUtils.createNumber("!A]FN&!/;");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test291()  throws Throwable  {
    try {
      byte byte0 = NumberUtils.max((byte)1, (byte) (-113), (byte) (-113));
      float float0 = NumberUtils.toFloat((String) null);
      // Declared exception: java.lang.NumberFormatException
      // org.apache.commons.lang3.StringUtils is not a valid number.
      NumberUtils.createNumber("org.apache.commons.lang3.StringUtils");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3078()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // Strings must not be null is not a valid number.
      NumberUtils.createNumber("Strings must not be null");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3596()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // org.apache.co9mons.lang3.StringUtils is not a valid number.
      NumberUtils.createNumber("org.apache.co9mons.lang3.StringUtils");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test212()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isDigits(")q");
      int int0 = NumberUtils.toInt(")q");
      int int1 = 2385;
      int int2 = 2905;
      int int3 = NumberUtils.min((-709), 2385, 2905);
      // Declared exception: java.lang.NumberFormatException
      // .K?cKsFFA_`+ is not a valid number.
      NumberUtils.createNumber(".K?cKsFFA_`+");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test132()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isDigits("!8wSV=(GLMW^");
      boolean boolean1 = NumberUtils.isDigits("!8wSV=(GLMW^");
      long long0 = 925L;
      long long1 = 925L;
      long long2 = NumberUtils.max(925L, 925L, 925L);
      byte byte0 = NumberUtils.toByte("!8wSV=(GLMW^", (byte)61);
      double[] doubleArray0 = new double[3];
      doubleArray0[0] = (double) 925L;
      doubleArray0[1] = (double) (byte)61;
      doubleArray0[2] = (double) (byte)61;
      double double0 = NumberUtils.min(doubleArray0);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"\"
      NumberUtils.createNumber("0x");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3199()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-\"
      NumberUtils.createNumber("-0X");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10722()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // Y&9_cGuD\"0:~b_}^f is not a valid number.
      NumberUtils.createNumber("Y&9_cGuD\"0:~b_}

public void test24()  throws Throwable  {
    try {
      float float0 = NumberUtils.toFloat("--");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      NumberUtils.createNumber("--");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3388()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      NumberUtils.createNumber("---0x(?: s|[s&&[^ ]])s*");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2035()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // l\"gmo}SHcq_ is not a valid number.
      NumberUtils.createNumber("l\"gmo}

public void test19576()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // Fh+ZbF is not a valid number.
      NumberUtils.createNumber("Fh+ZbF");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18036()  throws Throwable  {
    try {
      String string0 = ")F";
      // Declared exception: java.lang.NumberFormatException
      // )F is not a valid number.
      NumberUtils.createNumber(")F");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17346()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("8Je7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20459()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // oJJ4o\"KYZ>4=`9=ER3D is not a valid number.
      NumberUtils.createNumber("oJJ4o\"KYZ>4=`9=ER3D");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21377()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // FI[V.9K6w9K?8\"(J.Ew is not a valid number.
      NumberUtils.createNumber("FI[V.9K6w9K?8\"(J.Ew");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18822()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      //  is not a valid number. is not a valid number.
      NumberUtils.createNumber(" is not a valid number.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17876()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-0At,<ld8\"
      NumberUtils.createNumber("-0X0At,<ld8");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17739()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // For input string: \".BOq>\"
      NumberUtils.createNumber("0X.BOq>");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13853()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-J|1\"
      NumberUtils.createNumber("-0xJ|1");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16479()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"-0Atd,<ld8\"
      NumberUtils.createNumber("-0X0Atd,<ld8");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18625()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"->At,<ld8\"
      NumberUtils.createNumber("-0X>At,<ld8");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21167()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // E* is not a valid number.
      NumberUtils.createNumber("E*");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20368()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // -3x/=EFVu~5zc\"-)ez is not a valid number.
      NumberUtils.createNumber("-3x/=EFVu~5zc\"-)ez");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21312()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // Fh+,bj|F is not a valid number.
      NumberUtils.createNumber("Fh+,bj|F");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21666()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // VacEu? is not a valid number.
      NumberUtils.createNumber("VacEu?");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21260()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // '0<\"4#2eVPj+ is not a valid number.
      NumberUtils.createNumber("'0<\"4#2eVPj+");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20109()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // '08<\"4#2eVPj+ is not a valid number.
      NumberUtils.createNumber("'08<\"4#2eVPj+");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18807()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // KLV~Ya`=9iSE-Ef is not a valid number.
      NumberUtils.createNumber("KLV~Ya`=9iSE-Ef");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19735()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("2EOt5r`Ju^=3");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20095()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber(".");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21672()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("i%EOt5rJ1^=3");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21170()  throws Throwable  {
    try {
      String string0 = "0-wO-G4X~\\Ov,>*";
      // Declared exception: java.lang.NumberFormatException
      // 0-wO-G4X~Ov,>* is not a valid number.
      NumberUtils.createNumber("0-wO-G4X~Ov,>*");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20025()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // org.apache.commons.lang3.StringUtils is not a valid number.
      NumberUtils.createNumber("org.apache.commons.lang3.StringUtils");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17575()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // FI/V.36w!?8\"(J:Ew is not a valid number.
      NumberUtils.createNumber("FI/V.36w!?8\"(J:Ew");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14770()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"((8\"
      NumberUtils.createNumber("-0((8");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16596()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // -l is not a valid number.
      NumberUtils.createNumber("-l");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19470()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // E*1%TLg`a<Qu\"Q is not a valid number.
      NumberUtils.createNumber("E*1%TLg`a<Qu\"Q");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21086()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // .- is not a valid number.
      NumberUtils.createNumber(".-");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21350()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      NumberUtils.createNumber("--");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17219()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // oJKJ4o\"YZ>4=`9=E3D is not a valid number.
      NumberUtils.createNumber("oJKJ4o\"YZ>4=`9=E3D");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19330()  throws Throwable  {
    try {
      boolean boolean0 = NumberUtils.isNumber("0X'");
      // Declared exception: java.lang.NumberFormatException
      // 10.rJIllUSN is not a valid number.
      NumberUtils.createNumber("10.rJIllUSN");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17359()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // -x/=EFVu~zc\"-)ez is not a valid number.
      NumberUtils.createNumber("-x/=EFVu~zc\"-)ez");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5295()  throws Throwable  {
    try {
      String string0 = "Minimum abbreviation width is 4";
      int int0 = NumberUtils.min(100, 100, 70);
      Short short0 = new Short((short) (-493));
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("Minimum abbreviation width is 4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4538()  throws Throwable  {
    try {
      String string0 = "FI[V.3K6w9K?8\"(JYEw";
      // Declared exception: java.lang.NumberFormatException
      // FI[V.3K6w9K?8\"(JYEw is not a valid number.
      NumberUtils.createNumber("FI[V.3K6w9K?8\"(JYEw");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10288_dup1()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // FI[V.3K6w9K?8\"(JYEw is not a valid number.
      NumberUtils.createNumber("FI[V.3K6w9K?8\"(JYEw");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4189()  throws Throwable  {
    try {
      short short0 = NumberUtils.toShort("Aborting to protect against StackOverflowErro - output o one loop is Fhe input of another", (short) (-646));
      int int0 = NumberUtils.min((int) (short) (-646), (int) (short) (-646), (-181304087));
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"(8mU8<ACuqZVZ[quc\"
      NumberUtils.createNumber("0X(8mU8<ACuqZVZ[quc");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4082()  throws Throwable  {
    try {
      byte[] byteArray0 = new byte[4];
      byteArray0[0] = (byte) (-1);
      byte byte0 = NumberUtils.max(byteArray0);
      // Declared exception: java.lang.NumberFormatException
      // no message in exception (getMessage() returned null)
      NumberUtils.createNumber("...");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2558()  throws Throwable  {
    try {
      String string0 = "sG=2a$k'V\\7\\*pd{9";
      boolean boolean0 = NumberUtils.isNumber("sG=2a$k'V\u0007*pd{9");
      int int0 = 2;
      int int1 = NumberUtils.min(2, (-840), 2);
      boolean boolean1 = NumberUtils.isNumber("`i@1KN0WR7 2C=!I(");
      int int2 = (-2709);
      int int3 = NumberUtils.min((-2709), (-840), 2);
      // Declared exception: java.lang.NumberFormatException
      //  is not a valid number. is not a valid number.
      NumberUtils.createNumber_orig(" is not a valid number.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test10902()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // Z)F>L#I*e<hs:Vhf is not a valid number.
      NumberUtils.createNumber("Z)F>L#I*e<hs:Vhf");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2297()  throws Throwable  {
    try {
      int int0 = NumberUtils.min((-264438319), (-264438319), 51);
      String string0 = "`i@1KN0WR7 2C=!I(";
      boolean boolean0 = NumberUtils.isNumber("`i@1KN0WR7 2C=!I(");
      byte byte0 = (byte)65;
      byte byte1 = (byte)43;
      byte byte2 = NumberUtils.min((byte)8, (byte)65, (byte)43);
      int int1 = NumberUtils.min(1026, (-2709), (int) (byte)43);
      int[] intArray0 = new int[2];
      intArray0[0] = (-2709);
      intArray0[1] = 51;
      int int2 = NumberUtils.min(intArray0);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"(u=k&3K`2GM[T$L\"
      NumberUtils.createNumber_orig("0X(u=k&3K`2GM[T$L");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2239()  throws Throwable  {
    try {
      int int0 = NumberUtils.min((-264438319), (-264438319), 51);
      int int1 = (-1572);
      int int2 = NumberUtils.min(51, (-1572), (-2189));
      short short0 = (short)0;
      short short1 = NumberUtils.toShort("-0xi;wxXaw?", (short)0);
      // Declared exception: java.lang.NumberFormatException
      // Array cannot be empty. is not a valid number.
      NumberUtils.createNumber("Array cannot be empty.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test6626()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // eDAsYo~hoHD=}>).U-ix is not a valid number.
      NumberUtils.createNumber_orig("eDAsYo~hoHD=}>).U-ix");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10902()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // Z)F>L#I*e<hs:Vhf is not a valid number.
      NumberUtils.createNumber("Z)F>L#I*e<hs:Vhf");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2239()  throws Throwable  {
    try {
      int int0 = NumberUtils.min((-264438319), (-264438319), 51);
      int int1 = (-1572);
      int int2 = NumberUtils.min(51, (-1572), (-2189));
      short short0 = (short)0;
      short short1 = NumberUtils.toShort("-0xi;wxXaw?", (short)0);
      // Declared exception: java.lang.NumberFormatException
      // Array cannot be empty. is not a valid number.
      NumberUtils.createNumber("Array cannot be empty.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1691()  throws Throwable  {
    try {
      byte[] byteArray0 = new byte[4];
      byteArray0[0] = (byte) (-1);
      byteArray0[1] = (byte) (-22);
      byteArray0[2] = (byte)57;
      byteArray0[3] = (byte) (-64);
      byte byte0 = NumberUtils.min(byteArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      NumberUtils.createNumber("--");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1189()  throws Throwable  {
    try {
      short short0 = (short) (-1348);
      short short1 = NumberUtils.max((short)1337, (short) (-1348), (short) (-64));
      double[] doubleArray0 = new double[7];
      doubleArray0[0] = (double) (short) (-64);
      int int0 = NumberUtils.min((-916), 2147483645, (int) (short)1337);
      short short2 = (short)0;
      short short3 = NumberUtils.toShort("0x", (short)1337);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"\"
      NumberUtils.createNumber("0x");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test490()  throws Throwable  {
    try {
      byte[] byteArray0 = new byte[4];
      byteArray0[0] = (byte) (-1);
      byteArray0[1] = (byte) (-22);
      byte byte0 = (byte)57;
      byteArray0[2] = (byte)57;
      byte byte1 = (byte) (-64);
      byteArray0[3] = (byte) (-64);
      byte byte2 = NumberUtils.min(byteArray0);
      String string0 = "Aborting to protect against StackOverflowError - output of one loop is the input of another";
      // Declared exception: java.lang.NumberFormatException
      // Aborting to protect against StackOverflowError - output of one loop is the input of another is not a valid number.
      NumberUtils.createNumber("Aborting to protect against StackOverflowError - output of one loop is the input of another");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4802()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // Aborting to protect against StackOverflowErro - output o one loop is Fhe input of another is not a valid number.
      NumberUtils.createNumber("Aborting to protect against StackOverflowErro - output o one loop is Fhe input of another");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9546()  throws Throwable  {
    try {
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"n4\"
      NumberUtils.createNumber("n4");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}