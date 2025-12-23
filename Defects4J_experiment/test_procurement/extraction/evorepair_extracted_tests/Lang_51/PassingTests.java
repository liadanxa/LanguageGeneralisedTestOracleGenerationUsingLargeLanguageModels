// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.lang.System;
import org.apache.commons.lang.BooleanUtils;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class PassingTests {

public void test16757()  throws Throwable  {
    try {
      Boolean boolean0 = BooleanUtils.toBooleanObject(89, 89, 89, 89);
      String string0 = BooleanUtils.toStringOnOff(boolean0);
      boolean boolean1 = BooleanUtils.toBoolean("TL^;");
      boolean boolean2 = BooleanUtils.toBoolean_original("on");
      Boolean boolean3 = Boolean.valueOf(true);
      Integer integer0 = new Integer(89);
      // Declared exception: java.lang.NumberFormatException
      // Zero length string
      Integer.decode("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16076()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("tj^");
      Integer integer0 = new Integer((-634));
      Integer integer1 = new Integer((-634));
      Boolean boolean1 = BooleanUtils.toBooleanObject(integer1);
      String string0 = BooleanUtils.toStringOnOff(boolean1);
      boolean boolean2 = BooleanUtils.toBoolean("', has a length less than 2");
      boolean boolean3 = BooleanUtils.toBoolean("{up");
      Boolean boolean4 = Boolean.TRUE;
      Boolean[] booleanArray0 = new Boolean[7];
      booleanArray0[0] = boolean1;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The array must not contain any null elements
      BooleanUtils.xor(booleanArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test10383()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("!`");
      boolean boolean1 = BooleanUtils.toBoolean_original((String) null);
      String string0 = BooleanUtils.toStringTrueFalse(false);
      boolean boolean2 = BooleanUtils.toBoolean("TL^;");
      Boolean boolean3 = BooleanUtils.toBooleanObject("!`");
      String string1 = BooleanUtils.toStringTrueFalse((Boolean) null);
      Boolean boolean4 = Boolean.FALSE;
      Integer integer0 = BooleanUtils.toIntegerObject(boolean4);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("Array element ", "false", "false", "_r1Y");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5765()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("-0x");
      String string0 = BooleanUtils.toStringYesNo(true);
      int int0 = BooleanUtils.toInteger(false);
      boolean boolean1 = BooleanUtils.toBoolean((String) null);
      String string1 = BooleanUtils.toStringTrueFalse(false);
      String string2 = BooleanUtils.toString(false, "-0x", "false");
      boolean boolean2 = BooleanUtils.toBoolean("ShY}");
      Boolean boolean3 = BooleanUtils.toBooleanObject(110, 84, 110, 3);
      Integer integer0 = new Integer(3);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"VY?\"OV|\"
      Integer.valueOf("VY?\"OV|");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10383()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("!`");
      boolean boolean1 = BooleanUtils.toBoolean_original((String) null);
      String string0 = BooleanUtils.toStringTrueFalse(false);
      boolean boolean2 = BooleanUtils.toBoolean("TL^;");
      Boolean boolean3 = BooleanUtils.toBooleanObject("!`");
      String string1 = BooleanUtils.toStringTrueFalse((Boolean) null);
      Boolean boolean4 = Boolean.FALSE;
      Integer integer0 = BooleanUtils.toIntegerObject(boolean4);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("Array element ", "false", "false", "_r1Y");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5765()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("-0x");
      String string0 = BooleanUtils.toStringYesNo(true);
      int int0 = BooleanUtils.toInteger(false);
      boolean boolean1 = BooleanUtils.toBoolean((String) null);
      String string1 = BooleanUtils.toStringTrueFalse(false);
      String string2 = BooleanUtils.toString(false, "-0x", "false");
      boolean boolean2 = BooleanUtils.toBoolean("ShY}");
      Boolean boolean3 = BooleanUtils.toBooleanObject(110, 84, 110, 3);
      Integer integer0 = new Integer(3);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"VY?\"OV|\"
      Integer.valueOf("VY?\"OV|");
    }

public void test1545()  throws Throwable  {
    try {
      boolean boolean0 = true;
      Boolean boolean1 = new Boolean(true);
      Integer integer0 = new Integer(0);
      Integer integer1 = BooleanUtils.toIntegerObject(boolean1, integer0, integer0, integer0);
      int int0 = 18;
      Integer integer2 = new Integer(18);
      Integer integer3 = new Integer(18);
      Integer integer4 = new Integer(0);
      Boolean boolean2 = BooleanUtils.toBooleanObject(integer2, integer0, integer3, integer4);
      boolean boolean3 = BooleanUtils.toBoolean("op");
      String string0 = BooleanUtils.toStringTrueFalse(false);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1159()  throws Throwable  {
    try {
      Boolean boolean0 = Boolean.TRUE;
      String string0 = BooleanUtils.toStringTrueFalse(boolean0);
      boolean boolean1 = BooleanUtils.toBoolean("true");
      boolean boolean2 = BooleanUtils.toBoolean_original("true");
      Boolean boolean3 = BooleanUtils.negate(boolean0);
      boolean boolean4 = BooleanUtils.isNotTrue(boolean3);
      String string1 = ", '";
      String string2 = BooleanUtils.toString(true, ", '", (String) null);
      int int0 = (-1147);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match any specified value
      BooleanUtils.toBooleanObject((-2934), (-187), (-1147), 1073);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test204()  throws Throwable  {
    try {
      Boolean boolean0 = Boolean.TRUE;
      String string0 = BooleanUtils.toStringTrueFalse(boolean0);
      boolean boolean1 = BooleanUtils.toBoolean("true");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("3d1O4mDT8", " is not a valid number.", "true", "R=*5F1H7");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test88()  throws Throwable  {
    try {
      boolean boolean0 = true;
      Boolean boolean1 = new Boolean(true);
      Integer integer0 = new Integer(0);
      Integer integer1 = BooleanUtils.toIntegerObject(boolean1, integer0, integer0, integer0);
      Integer integer2 = new Integer(0);
      Integer integer3 = new Integer(0);
      Integer integer4 = new Integer(0);
      Boolean boolean2 = BooleanUtils.toBooleanObject(integer2, integer0, integer3, integer4);
      boolean boolean3 = BooleanUtils.toBoolean("on");
      String string0 = BooleanUtils.toStringTrueFalse(true);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test60()  throws Throwable  {
    try {
      Boolean boolean0 = BooleanUtils.toBooleanObject("false");
      String string0 = BooleanUtils.toStringYesNo(boolean0);
      Boolean boolean1 = null;
      String string1 = BooleanUtils.toStringTrueFalse((Boolean) null);
      String string2 = "The Integer did not match any specified value";
      boolean boolean2 = BooleanUtils.toBoolean("The Integer did not match any specified value");
      String string3 = BooleanUtils.toStringOnOff(boolean0);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \">|@XU* u<\"
      Integer.decode(">|@XU* u<");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test40()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("-0x");
      boolean boolean1 = BooleanUtils.toBoolean("-0x");
      Boolean boolean2 = Boolean.valueOf(false);
      String string0 = BooleanUtils.toStringOnOff(boolean2);
      Integer integer0 = BooleanUtils.toIntegerObject(boolean2);
      int int0 = (-478);
      Integer integer1 = new Integer((-478));
      Integer integer2 = BooleanUtils.toIntegerObject(false, integer0, integer1);
      int int1 = BooleanUtils.toInteger(false);
      Boolean boolean3 = Boolean.valueOf("org.apache.commons.lang.ArrayUtils");
      boolean boolean4 = BooleanUtils.isNotTrue(boolean3);
      String string1 = BooleanUtils.toStringYesNo(true);
      Boolean boolean5 = BooleanUtils.toBooleanObject("SdgVG");
      int int2 = BooleanUtils.toInteger(true);
      // Declared exception: java.lang.NumberFormatException
      // Zero length string
      Integer.decode("");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test28()  throws Throwable  {
    try {
      Boolean boolean0 = new Boolean(true);
      Integer integer0 = BooleanUtils.toIntegerObject(boolean0);
      boolean boolean1 = BooleanUtils.isNotFalse(boolean0);
      Boolean boolean2 = BooleanUtils.toBooleanObject("");
      boolean boolean3 = BooleanUtils.isFalse((Boolean) null);
      String string0 = BooleanUtils.toStringYesNo((Boolean) null);
      Boolean boolean4 = BooleanUtils.toBooleanObject("@a:Ec44o*qLJI");
      boolean[] booleanArray0 = new boolean[5];
      booleanArray0[0] = true;
      booleanArray0[1] = true;
      booleanArray0[2] = true;
      booleanArray0[3] = true;
      booleanArray0[4] = true;
      boolean boolean5 = BooleanUtils.xor(booleanArray0);
      boolean boolean6 = BooleanUtils.toBooleanDefaultIfNull((Boolean) null, true);
      String string1 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean7 = BooleanUtils.toBoolean_original("");
      Boolean boolean8 = BooleanUtils.toBooleanObject("@a:Ec44o*qLJI", "@a:Ec44o*qLJI", (String) null, "Q43]5Psc|");
      boolean boolean9 = BooleanUtils.isNotTrue(boolean0);
      String string2 = BooleanUtils.toString(true, (String) null, "M.5 Fi4<g!");
      String string3 = BooleanUtils.toStringOnOff(boolean0);
      boolean boolean10 = BooleanUtils.toBoolean("0x");
      Boolean boolean11 = BooleanUtils.toBooleanObject(1474, 1474, 0, 0);
      Integer integer1 = new Integer(0);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \", Length: \"
      Integer.valueOf(", Length: ");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11104()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("`");
      boolean boolean1 = BooleanUtils.toBoolean_original("=?)N+61");
      boolean boolean2 = BooleanUtils.toBoolean("=?)N+61");
      String string0 = BooleanUtils.toStringYesNo(true);
      boolean boolean3 = BooleanUtils.toBoolean("O ");
      boolean boolean4 = BooleanUtils.toBoolean("`");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("bpf%", "O ", "~vJc_1)", "true");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4955()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("A blank string is not a valid number");
      Boolean boolean1 = BooleanUtils.toBooleanObject("A blank string is not a valid number");
      String string0 = BooleanUtils.toStringOnOff((Boolean) null);
      boolean boolean2 = BooleanUtils.toBoolean("O[s9");
      boolean boolean3 = BooleanUtils.toBoolean_original("O[s9");
      String string1 = BooleanUtils.toStringOnOff(false);
      boolean boolean4 = true;
      Boolean[] booleanArray0 = new Boolean[3];
      booleanArray0[0] = null;
      booleanArray0[1] = null;
      booleanArray0[2] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The array must not contain any null elements
      BooleanUtils.xor(booleanArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1519()  throws Throwable  {
    try {
      boolean[] booleanArray0 = new boolean[1];
      booleanArray0[0] = true;
      boolean boolean0 = BooleanUtils.xor(booleanArray0);
      String string0 = BooleanUtils.toStringOnOff(true);
      String string1 = BooleanUtils.toStringOnOff(true);
      boolean boolean1 = BooleanUtils.toBoolean("on");
      Integer integer0 = BooleanUtils.toIntegerObject((Boolean) true);
      boolean boolean2 = BooleanUtils.toBoolean("on", "on", "");
      Integer integer1 = Integer.getInteger("}Nk2l1'LDl`(M}

public void test20634()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("To(");
      boolean boolean1 = BooleanUtils.toBoolean("dyFb\"X[#");
      String string0 = BooleanUtils.toString(false, "L&Ko6kRD87A", "dyFb\"X[#");
      Boolean[] booleanArray0 = new Boolean[9];
      Boolean boolean2 = new Boolean("dyFb\"X[#");
      booleanArray0[0] = boolean2;
      int int0 = (-2303);
      Integer integer0 = new Integer((-2303));
      Boolean boolean3 = BooleanUtils.toBooleanObject(integer0);
      booleanArray0[1] = boolean3;
      Boolean boolean4 = BooleanUtils.toBooleanObject(integer0);
      booleanArray0[2] = boolean4;
      Boolean boolean5 = BooleanUtils.toBooleanObject((-2303));
      booleanArray0[3] = boolean5;
      Boolean boolean6 = BooleanUtils.toBooleanObject(false);
      booleanArray0[4] = boolean6;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("L&Ko6kRD87A", "(sbXJiyCPQ:p)|0SV9Z", "(sbXJiyCPQ:p)|0SV9Z", "-0x");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17979()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("2N");
      boolean boolean1 = false;
      String string0 = BooleanUtils.toStringOnOff(true);
      boolean boolean2 = BooleanUtils.toBoolean("on");
      Boolean boolean3 = BooleanUtils.toBooleanObject(false);
      int int0 = (-2674);
      // Declared exception: java.lang.NumberFormatException
      // radix -2674 less than Character.MIN_RADIX
      Integer.valueOf("on", (-2674));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17556()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("tdY");
      boolean boolean1 = BooleanUtils.toBoolean("2N");
      String string0 = BooleanUtils.toStringOnOff(false);
      boolean boolean2 = BooleanUtils.toBoolean("tdY");
      Boolean boolean3 = BooleanUtils.toBooleanObject(false);
      Integer integer0 = null;
      // Declared exception: java.lang.NumberFormatException
      // radix -1365 less than Character.MIN_RADIX
      Integer.valueOf("off", (-1365));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3807()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean0 = BooleanUtils.toBoolean_original("true");
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean boolean1 = BooleanUtils.toBoolean("Y^ZL");
      int int0 = (-1827);
      Integer integer0 = new Integer((-1827));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match any specified value
      BooleanUtils.toBooleanObject(integer0, (Integer) null, (Integer) null, (Integer) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1169()  throws Throwable  {
    try {
      int int0 = 290;
      Boolean boolean0 = BooleanUtils.toBooleanObject(290);
      String string0 = BooleanUtils.toStringOnOff(false);
      boolean boolean1 = BooleanUtils.toBoolean_original("off");
      Integer integer0 = BooleanUtils.toIntegerObject(boolean0);
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean boolean2 = BooleanUtils.toBoolean("off");
      boolean[] booleanArray0 = new boolean[0];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Array is empty
      BooleanUtils.xor(booleanArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test465()  throws Throwable  {
    try {
      int int0 = 290;
      Boolean boolean0 = BooleanUtils.toBooleanObject(290);
      String string0 = BooleanUtils.toStringOnOff(true);
      boolean boolean1 = BooleanUtils.toBoolean_original("on");
      Integer integer0 = BooleanUtils.toIntegerObject(boolean0);
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean boolean2 = BooleanUtils.toBoolean("on");
      boolean[] booleanArray0 = new boolean[0];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Array is empty
      BooleanUtils.xor(booleanArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1999()  throws Throwable  {
    try {
      int int0 = 0;
      Boolean boolean0 = BooleanUtils.toBooleanObject(0, 0, 0, 0);
      String string0 = BooleanUtils.toStringTrueFalse(boolean0);
      Boolean boolean1 = BooleanUtils.toBooleanObject("true");
      Boolean boolean2 = BooleanUtils.negate(boolean1);
      boolean boolean3 = BooleanUtils.toBoolean_original("true");
      String string1 = BooleanUtils.toString(false, "true", "The String did not match any specified value");
      Boolean boolean4 = Boolean.FALSE;
      boolean boolean5 = BooleanUtils.toBoolean(boolean4);
      Boolean boolean6 = new Boolean("0x");
      String string2 = BooleanUtils.toStringOnOff(false);
      String string3 = BooleanUtils.toStringOnOff(true);
      Boolean boolean7 = BooleanUtils.toBooleanObject((-320));
      Boolean[] booleanArray0 = new Boolean[2];
      booleanArray0[1] = boolean0;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The array must not contain any null elements
      BooleanUtils.xor(booleanArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test44()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("r?ooo#l9lpJr>BP@h0o");
      String string0 = BooleanUtils.toStringYesNo(false);
      Boolean boolean1 = new Boolean("/Y/)5aSv$n\")qdA#^:S");
      boolean boolean2 = BooleanUtils.toBoolean(boolean1);
      Boolean boolean3 = BooleanUtils.toBooleanObject(0, 0, 0, 0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((Boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringOnOff(false);
      Boolean boolean0 = BooleanUtils.toBooleanObject(465);
      boolean boolean1 = BooleanUtils.isNotFalse(boolean0);
      boolean boolean2 = BooleanUtils.isNotTrue(boolean0);
      boolean boolean3 = BooleanUtils.toBoolean_original("");
      Boolean boolean4 = BooleanUtils.toBooleanObject(0, 465, 0, 0);
      String string1 = BooleanUtils.toString(boolean0, "", "off", "");
      boolean boolean5 = BooleanUtils.toBoolean_original((String) null);
      boolean boolean6 = BooleanUtils.toBoolean(boolean0);
      String string2 = BooleanUtils.toStringOnOff(false);
      Integer integer0 = new Integer((-2284));
      Boolean boolean7 = BooleanUtils.toBooleanObject(integer0);
      String string3 = BooleanUtils.toStringTrueFalse(boolean7);
      Boolean boolean8 = BooleanUtils.toBooleanObject((-729));
      boolean boolean9 = BooleanUtils.isNotFalse(boolean8);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("The String did not match any specified value", " is not a valid number.", "", "uiVIj");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17931()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("YPC");
      boolean boolean1 = BooleanUtils.toBoolean("YPC");
      String string0 = "+\">r";
      boolean boolean2 = BooleanUtils.toBoolean_original("+\">r");
      Boolean[] booleanArray0 = new Boolean[4];
      Boolean boolean3 = Boolean.valueOf(true);
      booleanArray0[0] = boolean3;
      Boolean boolean4 = BooleanUtils.toBooleanObject(".ppy~)narw&-]");
      booleanArray0[1] = null;
      Boolean boolean5 = BooleanUtils.toBooleanObject(true);
      booleanArray0[2] = boolean5;
      Boolean boolean6 = new Boolean("{}");
      booleanArray0[3] = boolean6;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The array must not contain any null elements
      BooleanUtils.xor(booleanArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19043()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("YPC");
      boolean boolean1 = BooleanUtils.toBoolean("YPC");
      boolean boolean2 = BooleanUtils.toBoolean_original("+\">r");
      Boolean[] booleanArray0 = new Boolean[4];
      Boolean boolean3 = Boolean.valueOf(true);
      booleanArray0[0] = boolean3;
      boolean boolean4 = BooleanUtils.toBoolean("YPC");
      Integer integer0 = new Integer(1916);
      Boolean boolean5 = BooleanUtils.toBooleanObject(integer0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The array must not contain any null elements
      BooleanUtils.xor(booleanArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1604()  throws Throwable  {
    try {
      Boolean boolean0 = BooleanUtils.toBooleanObject((-4020), 0, (-4020), 0);
      Boolean boolean1 = BooleanUtils.negate(boolean0);
      String string0 = BooleanUtils.toStringOnOff(boolean1);
      boolean boolean2 = BooleanUtils.toBoolean_original(":");
      boolean boolean3 = BooleanUtils.toBoolean("org.apache.commons.lang.BooleanUtils");
      String string1 = BooleanUtils.toStringTrueFalse(true);
      Integer integer0 = new Integer(0);
      Integer integer1 = BooleanUtils.toIntegerObject(false, integer0, integer0);
      Integer integer2 = new Integer((-4020));
      Integer integer3 = BooleanUtils.toIntegerObject(false, integer0, integer1);
      Integer integer4 = new Integer((-4020));
      Integer integer5 = BooleanUtils.toIntegerObject(false, integer4, integer2);
      String string2 = BooleanUtils.toStringOnOff(boolean0);
      int int0 = BooleanUtils.toInteger(false);
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean boolean4 = BooleanUtils.toBoolean("true");
      Boolean boolean5 = Boolean.TRUE;
      Boolean[] booleanArray0 = new Boolean[4];
      Boolean boolean6 = BooleanUtils.toBooleanObject(integer1, integer0, integer4, integer5);
      booleanArray0[0] = boolean6;
      booleanArray0[1] = boolean0;
      booleanArray0[2] = boolean0;
      Boolean boolean7 = Boolean.TRUE;
      booleanArray0[3] = boolean7;
      Boolean boolean8 = BooleanUtils.xor(booleanArray0);
      boolean[] booleanArray1 = new boolean[0];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Array is empty
      BooleanUtils.xor(booleanArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1108()  throws Throwable  {
    try {
      Boolean boolean0 = BooleanUtils.toBooleanObject((-4020), 0, (-4020), 0);
      Boolean boolean1 = BooleanUtils.negate(boolean0);
      String string0 = BooleanUtils.toStringOnOff(boolean1);
      boolean boolean2 = BooleanUtils.toBoolean_original("on");
      boolean boolean3 = BooleanUtils.toBoolean("org.apache.commons.lang.BooleanUtils");
      String string1 = BooleanUtils.toStringTrueFalse(true);
      Integer integer0 = new Integer(0);
      Integer integer1 = BooleanUtils.toIntegerObject(false, integer0, integer0);
      String string2 = BooleanUtils.toStringOnOff(true);
      Boolean boolean4 = BooleanUtils.toBooleanObject(0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match any specified value
      BooleanUtils.toBooleanObject(0, 2128, 299, (-404));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1050()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean0 = BooleanUtils.toBoolean((String) null);
      String string1 = BooleanUtils.toStringOnOff(false);
      boolean boolean1 = BooleanUtils.toBoolean_original("true");
      Boolean boolean2 = BooleanUtils.toBooleanObject(0);
      boolean boolean3 = BooleanUtils.isNotTrue(boolean2);
      int int0 = BooleanUtils.toInteger(true);
      Boolean boolean4 = BooleanUtils.toBooleanObject("The String did not match any specified value");
      boolean boolean5 = BooleanUtils.isNotFalse((Boolean) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("The String did not match any specified value", "false", "false", "off");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test992()  throws Throwable  {
    try {
      boolean boolean0 = true;
      Boolean boolean1 = Boolean.valueOf(true);
      boolean boolean2 = BooleanUtils.toBoolean("TB6h");
      boolean boolean3 = true;
      Boolean boolean4 = BooleanUtils.toBooleanObject(true);
      Boolean boolean5 = BooleanUtils.toBooleanObject("+N<-U~^qg!)=mc*O5");
      Boolean[] booleanArray0 = new Boolean[0];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Array is empty
      BooleanUtils.xor(booleanArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11339()  throws Throwable  {
    try {
      Integer integer0 = new Integer(1);
      Boolean boolean0 = BooleanUtils.toBooleanObject(integer0);
      boolean boolean1 = BooleanUtils.toBoolean("u;>");
      boolean boolean2 = BooleanUtils.toBoolean_original("ON2bS");
      boolean boolean3 = BooleanUtils.toBoolean("u;>");
      Integer integer1 = new Integer(1);
      Integer integer2 = null;
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"ON2bS\"
      Integer.decode("ON2bS");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4872()  throws Throwable  {
    try {
      Boolean boolean0 = BooleanUtils.toBooleanObject(826);
      String string0 = BooleanUtils.toStringTrueFalse(boolean0);
      boolean boolean1 = BooleanUtils.toBooleanDefaultIfNull(boolean0, true);
      boolean boolean2 = BooleanUtils.toBoolean_original("true");
      Boolean boolean3 = BooleanUtils.toBooleanObject(120);
      Integer integer0 = new Integer(120);
      Boolean boolean4 = new Boolean(false);
      String string1 = BooleanUtils.toStringYesNo(boolean4);
      Boolean boolean5 = BooleanUtils.toBooleanObject((-450));
      Boolean boolean6 = BooleanUtils.toBooleanObject((-450));
      boolean boolean7 = BooleanUtils.toBoolean("true");
      String string2 = BooleanUtils.toStringOnOff(false);
      Integer integer1 = new Integer(43);
      int int0 = 60;
      Integer integer2 = new Integer(120);
      Integer integer3 = new Integer((-450));
      Boolean boolean8 = new Boolean(true);
      Boolean boolean9 = Boolean.valueOf("off");
      Boolean boolean10 = BooleanUtils.negate(boolean9);
      Integer integer4 = new Integer(2);
      Integer integer5 = BooleanUtils.toIntegerObject(boolean10, (Integer) null, (Integer) null, integer4);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"The Integer did not match either specified value\"
      Integer.valueOf("The Integer did not match either specified value", 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2321()  throws Throwable  {
    try {
      Boolean boolean0 = BooleanUtils.toBooleanObject(826);
      String string0 = BooleanUtils.toStringTrueFalse(boolean0);
      boolean boolean1 = BooleanUtils.toBooleanDefaultIfNull(boolean0, true);
      boolean boolean2 = BooleanUtils.toBoolean_original("true");
      Boolean boolean3 = BooleanUtils.toBooleanObject(120);
      Integer integer0 = new Integer(120);
      Integer integer1 = BooleanUtils.toIntegerObject(boolean3, integer0, integer0, integer0);
      Boolean boolean4 = BooleanUtils.toBooleanObject(120, 120, 120, 839);
      Boolean boolean5 = BooleanUtils.toBooleanObject(integer0);
      boolean boolean6 = BooleanUtils.toBoolean((-900));
      boolean boolean7 = BooleanUtils.toBoolean("w j7w,D0snbTvIGRx3#");
      Boolean boolean8 = BooleanUtils.toBooleanObject("true", "true", ", Length: ", "w j7w,D0snbTvIGRx3#");
      Boolean boolean9 = BooleanUtils.toBooleanObject(false);
      Boolean boolean10 = BooleanUtils.toBooleanObject(120);
      Boolean boolean11 = BooleanUtils.negate(boolean10);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \", Length: \"
      Integer.valueOf(", Length: ");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1758()  throws Throwable  {
    try {
      Boolean boolean0 = BooleanUtils.toBooleanObject(826);
      String string0 = BooleanUtils.toStringOnOff(boolean0);
      boolean boolean1 = BooleanUtils.toBooleanDefaultIfNull(boolean0, true);
      boolean boolean2 = BooleanUtils.toBoolean_original("on");
      Boolean boolean3 = BooleanUtils.toBooleanObject(120);
      Integer integer0 = new Integer(120);
      Integer integer1 = BooleanUtils.toIntegerObject(boolean3, integer0, integer0, integer0);
      Boolean boolean4 = BooleanUtils.toBooleanObject(120, 120, 120, 839);
      Boolean boolean5 = BooleanUtils.toBooleanObject(integer0);
      boolean boolean6 = BooleanUtils.toBoolean((-900));
      boolean boolean7 = BooleanUtils.toBoolean("w j7w,D0snbTvIGRx3#");
      Boolean boolean8 = BooleanUtils.toBooleanObject("on", "on", ", Length: ", "w j7w,D0snbTvIGRx3#");
      Boolean boolean9 = BooleanUtils.toBooleanObject(false);
      Boolean boolean10 = BooleanUtils.toBooleanObject(120);
      Boolean boolean11 = BooleanUtils.negate(boolean10);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \", Length: \"
      Integer.valueOf(", Length: ");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1604_dup1()  throws Throwable  {
    try {
      Boolean boolean0 = BooleanUtils.toBooleanObject(826);
      String string0 = BooleanUtils.toStringYesNo(boolean0);
      boolean boolean1 = true;
      boolean boolean2 = BooleanUtils.toBooleanDefaultIfNull(boolean0, true);
      boolean boolean3 = BooleanUtils.toBoolean_original("yes");
      Boolean boolean4 = BooleanUtils.toBooleanObject(120);
      Integer integer0 = new Integer(120);
      Integer integer1 = BooleanUtils.toIntegerObject(boolean4, integer0, integer0, integer0);
      Boolean boolean5 = BooleanUtils.toBooleanObject(120, 120, 120, 839);
      Boolean boolean6 = BooleanUtils.toBooleanObject(integer0);
      boolean boolean7 = BooleanUtils.toBoolean("yes");
      String string1 = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("BO/'", "FoX%kT9ct4cx88", "", (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean(";>");
      Boolean boolean1 = new Boolean(";>");
      Boolean boolean2 = BooleanUtils.negate(boolean1);
      String string0 = BooleanUtils.toStringOnOff(false);
      boolean boolean3 = true;
      Boolean boolean4 = BooleanUtils.toBooleanObject(true);
      int int0 = BooleanUtils.toInteger(false, 114, 114);
      Integer integer0 = new Integer(114);
      boolean boolean5 = BooleanUtils.toBoolean(integer0, integer0, integer0);
      Integer integer1 = new Integer(114);
      Boolean boolean6 = BooleanUtils.toBooleanObject(integer1);
      int int1 = 4340;
      int int2 = 78;
      Boolean boolean7 = BooleanUtils.toBooleanObject(114, 4340, 114, 78);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match any specified value
      BooleanUtils.toBooleanObject(45, 114, 114, 114);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15481()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("on");
      boolean boolean1 = BooleanUtils.toBoolean_original("L");
      Boolean boolean2 = BooleanUtils.toBooleanObject("on", "L", "on", "L");
      boolean boolean3 = BooleanUtils.isNotTrue(boolean2);
      String string0 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean4 = BooleanUtils.toBoolean_original("0rg];X.^!sv`");
      boolean boolean5 = BooleanUtils.toBoolean("The Integer did not match either specified value");
      boolean boolean6 = BooleanUtils.toBoolean_original("t%FP");
      Integer integer0 = new Integer(625);
      Integer integer1 = Integer.getInteger("The Integer did not match either specified value", integer0);
      int int0 = 45;
      Integer integer2 = new Integer(678);
      Integer integer3 = new Integer(45);
      Boolean boolean7 = BooleanUtils.toBooleanObject(integer3);
      boolean boolean8 = BooleanUtils.toBoolean("true");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match any specified value
      BooleanUtils.toBooleanObject(78, 65, 68, 3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14812()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean0 = BooleanUtils.toBoolean_original("ue");
      boolean boolean1 = BooleanUtils.toBoolean("true");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15740()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("r4yew");
      Boolean boolean1 = Boolean.valueOf("r4yew");
      boolean boolean2 = BooleanUtils.toBoolean_original("w7t");
      boolean boolean3 = BooleanUtils.toBoolean("TxuBq68(p~");
      boolean boolean4 = BooleanUtils.toBoolean("c");
      boolean boolean5 = BooleanUtils.toBoolean("w7t");
      String string0 = BooleanUtils.toString(false, "t3#", "c");
      boolean boolean6 = BooleanUtils.toBoolean("yes");
      String string1 = BooleanUtils.toStringYesNo(false);
      Boolean boolean7 = Boolean.FALSE;
      Integer integer0 = BooleanUtils.toIntegerObject(boolean7);
      int int0 = BooleanUtils.toInteger(true, (-1472), (-1472));
      boolean[] booleanArray0 = new boolean[0];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Array is empty
      BooleanUtils.xor(booleanArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16095()  throws Throwable  {
    try {
      String string0 = "on";
      boolean boolean0 = BooleanUtils.toBoolean("on");
      boolean boolean1 = BooleanUtils.toBoolean_original("jbM7u;[~Q ;M");
      boolean boolean2 = BooleanUtils.toBoolean("Tff");
      boolean boolean3 = BooleanUtils.toBoolean("tfa");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13453()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("jbM7u;[~Q ;M");
      boolean boolean1 = BooleanUtils.toBoolean("off");
      boolean boolean2 = BooleanUtils.toBoolean("t3#");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("jbM7u;[~Q ;M", "off", "Y]-c", "8 '>Jm*3Be>bZqYg2");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12579()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("on");
      boolean boolean1 = BooleanUtils.toBoolean_original("jbM7u;[~Q ;M");
      boolean boolean2 = BooleanUtils.toBoolean("Tff");
      boolean boolean3 = BooleanUtils.toBoolean("tfa");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16159()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("jbM7u;[~Q ;M");
      boolean boolean1 = BooleanUtils.toBoolean("off");
      String string0 = "Y]-c";
      boolean boolean2 = BooleanUtils.toBoolean("t3#");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("jbM7u;[~Q ;M", "off", "Y]-c", "8 '>Jm*3Be>bZqYg2");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16086()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("jbM7u;[~Q ;M");
      boolean boolean1 = BooleanUtils.toBoolean("of");
      boolean boolean2 = BooleanUtils.toBoolean("t3#");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("jbM7u;[~Q ;M", "of", "Y]-c", "1;Qzd5");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13861()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("on");
      boolean boolean1 = BooleanUtils.toBoolean_original("L");
      Boolean boolean2 = BooleanUtils.toBooleanObject("on", "L", "on", "L");
      boolean boolean3 = BooleanUtils.isNotTrue(boolean2);
      String string0 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean4 = BooleanUtils.toBoolean_original("0rg];X.^!sv`");
      boolean boolean5 = BooleanUtils.toBoolean("The Integer did not match either specified value");
      boolean boolean6 = BooleanUtils.toBoolean_original("t%FP");
      Integer integer0 = new Integer(102);
      Integer integer1 = new Integer(625);
      Integer integer2 = Integer.getInteger("The Integer did not match either specified value", integer1);
      int int0 = 45;
      Integer integer3 = new Integer(678);
      Integer integer4 = new Integer(45);
      Boolean boolean7 = BooleanUtils.toBooleanObject(integer4);
      boolean boolean8 = BooleanUtils.toBoolean("true");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match any specified value
      BooleanUtils.toBooleanObject(78, 65, 68, 3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11934()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("on");
      boolean boolean1 = BooleanUtils.toBoolean_original("jbM7u;[~Q ;M");
      boolean boolean2 = BooleanUtils.toBoolean_original("Tff");
      Boolean boolean3 = BooleanUtils.toBooleanObject(117);
      boolean boolean4 = BooleanUtils.toBoolean("off");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9076()  throws Throwable  {
    try {
      Boolean boolean0 = new Boolean("yn");
      Boolean boolean1 = BooleanUtils.toBooleanObject(117);
      Boolean boolean2 = BooleanUtils.negate(boolean1);
      boolean boolean3 = BooleanUtils.isFalse(boolean2);
      boolean boolean4 = BooleanUtils.toBoolean("OL");
      String string0 = "^]E!+";
      Integer integer0 = new Integer(78);
      Integer integer1 = Integer.getInteger("^]E!+", integer0);
      Integer integer2 = new Integer(78);
      Integer integer3 = new Integer((-710));
      Boolean boolean5 = BooleanUtils.toBooleanObject(integer1, integer2, integer2, integer3);
      boolean boolean6 = BooleanUtils.isNotFalse(boolean5);
      Boolean boolean7 = BooleanUtils.negate(boolean0);
      Boolean boolean8 = BooleanUtils.toBooleanObject("^]E!+");
      boolean boolean9 = BooleanUtils.isFalse((Boolean) null);
      String string1 = "-0x";
      boolean boolean10 = BooleanUtils.toBoolean_original("yn");
      Boolean boolean11 = Boolean.valueOf("^]E!+");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((Boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7705()  throws Throwable  {
    try {
      String string0 = "on";
      boolean boolean0 = BooleanUtils.toBoolean("on");
      int int0 = 117;
      Boolean boolean1 = BooleanUtils.toBooleanObject(117);
      Boolean boolean2 = BooleanUtils.negate(boolean1);
      boolean boolean3 = BooleanUtils.isNotTrue(boolean2);
      String string1 = "OL";
      boolean boolean4 = BooleanUtils.toBoolean("OL");
      Integer integer0 = new Integer(0);
      int int1 = 1974;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match any specified value
      BooleanUtils.toBooleanObject(122, 97, (-197), 101);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5099()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean((-233));
      Boolean boolean1 = BooleanUtils.toBooleanObject("");
      boolean boolean2 = BooleanUtils.isFalse((Boolean) null);
      boolean boolean3 = BooleanUtils.isNotFalse((Boolean) null);
      boolean boolean4 = BooleanUtils.isTrue((Boolean) null);
      boolean boolean5 = BooleanUtils.toBoolean_original("");
      Boolean boolean6 = Boolean.valueOf((String) null);
      boolean boolean7 = BooleanUtils.isFalse(boolean6);
      boolean boolean8 = BooleanUtils.toBoolean_original("-0x");
      Boolean boolean9 = Boolean.valueOf("Array element ");
      boolean boolean10 = BooleanUtils.isFalse(boolean6);
      boolean boolean11 = BooleanUtils.toBoolean("-0x");
      Boolean boolean12 = Boolean.valueOf("Array element ");
      boolean boolean13 = BooleanUtils.toBoolean_original("<pv`O,");
      boolean boolean14 = BooleanUtils.toBoolean((String) null);
      String string0 = BooleanUtils.toStringOnOff(boolean6);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2612()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("yes");
      String string0 = "The String did not match either specified value";
      boolean boolean1 = BooleanUtils.toBoolean("%x,v/}]h");
      Boolean[] booleanArray0 = new Boolean[7];
      Integer integer0 = new Integer((-997));
      Boolean boolean2 = BooleanUtils.toBooleanObject(integer0);
      booleanArray0[0] = boolean2;
      Boolean boolean3 = Boolean.valueOf((String) null);
      booleanArray0[1] = boolean3;
      Integer integer1 = new Integer((-2410));
      Boolean boolean4 = BooleanUtils.toBooleanObject(integer1);
      booleanArray0[2] = boolean4;
      Boolean boolean5 = BooleanUtils.toBooleanObject(integer0);
      booleanArray0[3] = boolean5;
      Boolean boolean6 = BooleanUtils.toBooleanObject(false);
      booleanArray0[4] = boolean6;
      Boolean boolean7 = Boolean.valueOf("yes");
      booleanArray0[6] = boolean7;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The array must not contain any null elements
      BooleanUtils.xor(booleanArray0);
    }

public void test1166()  throws Throwable  {
    try {
      int int0 = 1159;
      Boolean boolean0 = BooleanUtils.toBooleanObject(0, 102, 0, 1159);
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean boolean1 = BooleanUtils.toBoolean("i1", "i1", "<]2?@p7TSIg>");
      boolean boolean2 = BooleanUtils.toBoolean("i1");
      Integer integer0 = new Integer(117);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      Integer.decode((String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8()  throws Throwable  {
    try {
      int int0 = 1159;
      Boolean boolean0 = BooleanUtils.toBooleanObject(0, 102, 0, 1159);
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean boolean1 = BooleanUtils.toBoolean("i1", "i1", "<]2?@p7TSIg>");
      boolean boolean2 = BooleanUtils.toBoolean((String) null);
      Integer integer0 = new Integer(117);
      Integer integer1 = new Integer(2196);
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      Integer.decode((String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6()  throws Throwable  {
    try {
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean boolean0 = BooleanUtils.toBoolean("~/ LpSwzo7");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match any specified value
      BooleanUtils.toBooleanObject(1291, 116, 116, 116);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12198()  throws Throwable  {
    try {
      boolean boolean0 = true;
      String string0 = BooleanUtils.toStringYesNo(true);
      String string1 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean1 = BooleanUtils.toBoolean((String) null);
      boolean boolean2 = BooleanUtils.toBoolean(" /");
      boolean boolean3 = BooleanUtils.toBoolean_original("true");
      boolean boolean4 = BooleanUtils.toBoolean_original("yes");
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"The array must not contain any null elements\"
      Integer.decode("The array must not contain any null elements");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11447()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringYesNo(true);
      String string1 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean0 = BooleanUtils.toBoolean((String) null);
      boolean boolean1 = BooleanUtils.toBoolean(" /");
      boolean boolean2 = BooleanUtils.toBoolean_original("true");
      boolean boolean3 = BooleanUtils.toBoolean_original("yes");
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"The array must not contain any null elements\"
      Integer.decode("The array must not contain any null elements");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3515()  throws Throwable  {
    try {
      Boolean boolean0 = new Boolean(false);
      boolean boolean1 = BooleanUtils.isNotTrue(boolean0);
      Boolean boolean2 = new Boolean("ZZRx69~x/2f5?F_RyDT");
      Boolean boolean3 = Boolean.TRUE;
      boolean boolean4 = BooleanUtils.isFalse(boolean3);
      Integer integer0 = new Integer(13);
      Integer integer1 = Integer.getInteger("8uZ63S}ABM;g%J", 3);
      Integer integer2 = new Integer((-836));
      boolean boolean5 = BooleanUtils.toBoolean(663);
      int int0 = BooleanUtils.toInteger(true);
      boolean boolean6 = BooleanUtils.toBoolean_original("aes");
      String string0 = BooleanUtils.toStringYesNo(false);
      boolean boolean7 = BooleanUtils.toBoolean("8uZ63S}

public void test3347()  throws Throwable  {
    try {
      Boolean boolean0 = new Boolean("");
      boolean boolean1 = BooleanUtils.isFalse(boolean0);
      Integer integer0 = new Integer(3);
      Integer integer1 = Integer.getInteger("", 3);
      Integer integer2 = BooleanUtils.toIntegerObject(boolean0, integer0, integer1, integer0);
      boolean boolean2 = BooleanUtils.toBoolean(663);
      int int0 = BooleanUtils.toInteger(true);
      boolean[] booleanArray0 = new boolean[8];
      booleanArray0[0] = true;
      booleanArray0[1] = true;
      booleanArray0[2] = true;
      booleanArray0[3] = true;
      booleanArray0[4] = true;
      booleanArray0[5] = true;
      booleanArray0[6] = true;
      booleanArray0[7] = true;
      boolean boolean3 = BooleanUtils.xor(booleanArray0);
      boolean boolean4 = BooleanUtils.toBoolean_original("");
      Boolean boolean5 = Boolean.TRUE;
      String string0 = BooleanUtils.toStringTrueFalse(boolean5);
      String string1 = BooleanUtils.toStringYesNo(true);
      String string2 = "";
      Boolean boolean6 = Boolean.valueOf("bjVt");
      boolean boolean7 = BooleanUtils.toBoolean("bjVt");
      Boolean[] booleanArray1 = new Boolean[0];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Array is empty
      BooleanUtils.xor(booleanArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test38_dup1()  throws Throwable  {
    try {
      boolean boolean0 = false;
      String string0 = BooleanUtils.toStringOnOff(false);
      Boolean boolean1 = BooleanUtils.toBooleanObject(120);
      Integer integer0 = new Integer(0);
      Integer integer1 = BooleanUtils.toIntegerObject(boolean1, integer0, integer0, integer0);
      Integer integer2 = Integer.getInteger("off");
      Integer integer3 = BooleanUtils.toIntegerObject(boolean1, (Integer) null, integer1, (Integer) null);
      Boolean boolean2 = BooleanUtils.toBooleanObject(integer1);
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean[] booleanArray0 = new boolean[9];
      booleanArray0[0] = false;
      booleanArray0[1] = false;
      booleanArray0[2] = false;
      booleanArray0[3] = false;
      booleanArray0[4] = false;
      booleanArray0[5] = false;
      booleanArray0[6] = false;
      booleanArray0[7] = false;
      booleanArray0[8] = false;
      boolean boolean3 = BooleanUtils.xor(booleanArray0);
      Integer integer4 = new Integer(0);
      Integer integer5 = new Integer(0);
      Integer integer6 = Integer.getInteger("y*?Dyi@F*eWj", integer1);
      boolean boolean4 = BooleanUtils.toBoolean(integer4, integer5, integer6);
      boolean boolean5 = BooleanUtils.toBoolean("off");
      String string1 = BooleanUtils.toStringTrueFalse(false);
      boolean boolean6 = BooleanUtils.toBoolean_original("v^}C 1uTM3|OS4==W");
      Boolean[] booleanArray1 = new Boolean[0];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Array is empty
      BooleanUtils.xor(booleanArray1);
    }

public void test20307()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("sf");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject(".k.fy)1psa", "sf", "sf", ", Length: 0");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12560()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("oR");
      boolean boolean1 = BooleanUtils.toBoolean("0x");
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"oR\"
      Integer.valueOf("oR");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3707()  throws Throwable  {
    try {
      String string0 = "true";
      boolean boolean0 = BooleanUtils.toBoolean("on");
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"on\"
      Integer.valueOf("on");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1763()  throws Throwable  {
    try {
      Boolean boolean0 = BooleanUtils.toBooleanObject(true);
      Boolean boolean1 = BooleanUtils.toBooleanObject(568);
      boolean boolean2 = BooleanUtils.toBoolean(boolean1);
      String string0 = "true";
      boolean boolean3 = BooleanUtils.toBoolean("true");
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"true\"
      Integer.valueOf("true");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15706()  throws Throwable  {
    try {
      Boolean boolean0 = new Boolean("0>x");
      boolean boolean1 = BooleanUtils.toBoolean_original("T&<");
      boolean boolean2 = BooleanUtils.toBoolean("0>x");
      Integer integer0 = Integer.getInteger("T&<");
      Integer integer1 = new Integer((-2631));
      Boolean boolean3 = BooleanUtils.toBooleanObject((Integer) null, integer1, integer1, (Integer) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("9.@;", "Index: ", "0>x", "0x");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7834()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("v.Q");
      String string0 = BooleanUtils.toStringOnOff(false);
      Integer integer0 = new Integer(108);
      Boolean boolean1 = BooleanUtils.toBooleanObject(integer0);
      String string1 = BooleanUtils.toStringTrueFalse(boolean1);
      String string2 = BooleanUtils.toStringOnOff(false);
      int int0 = BooleanUtils.toInteger(false);
      int int1 = BooleanUtils.toInteger(false);
      String string3 = BooleanUtils.toStringYesNo(false);
      boolean boolean2 = BooleanUtils.toBoolean_original("true");
      boolean[] booleanArray0 = new boolean[3];
      booleanArray0[0] = false;
      booleanArray0[1] = false;
      booleanArray0[2] = false;
      boolean boolean3 = BooleanUtils.xor(booleanArray0);
      Boolean boolean4 = Boolean.valueOf("v.Q");
      boolean boolean5 = BooleanUtils.toBoolean_original("%@");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((Boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2194()  throws Throwable  {
    try {
      int int0 = BooleanUtils.toInteger(true);
      boolean boolean0 = BooleanUtils.toBoolean_original("");
      Boolean boolean1 = BooleanUtils.toBooleanObject(893);
      String string0 = "-0x";
      String string1 = BooleanUtils.toString(boolean1, "", "{}", "-0x");
      int int1 = 0;
      Boolean boolean2 = BooleanUtils.toBooleanObject(0);
      Boolean boolean3 = BooleanUtils.negate(boolean2);
      Boolean boolean4 = BooleanUtils.negate(boolean2);
      boolean boolean5 = BooleanUtils.toBoolean("-0x");
      Boolean boolean6 = Boolean.valueOf("-0x");
      boolean boolean7 = BooleanUtils.isFalse(boolean4);
      String string2 = BooleanUtils.toString(boolean6, "", ";K1nnNB/KvbE6", "off");
      BooleanUtils booleanUtils0 = new BooleanUtils();
      Boolean[] booleanArray0 = new Boolean[8];
      booleanArray0[0] = boolean6;
      booleanArray0[1] = boolean3;
      Boolean boolean8 = BooleanUtils.toBooleanObject(true);
      booleanArray0[2] = boolean8;
      booleanArray0[3] = boolean3;
      booleanArray0[4] = boolean4;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match any specified value
      BooleanUtils.toBooleanObject((-1152), (-3409), 97, 97);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test749()  throws Throwable  {
    try {
      String string0 = "*-";
      boolean boolean0 = BooleanUtils.toBoolean("*-");
      Boolean[] booleanArray0 = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((Boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3959()  throws Throwable  {
    try {
      boolean boolean0 = false;
      int int0 = BooleanUtils.toInteger(false);
      int int1 = BooleanUtils.toInteger(false);
      String string0 = BooleanUtils.toStringOnOff(false);
      boolean boolean1 = BooleanUtils.toBoolean_original("TMS<");
      boolean[] booleanArray0 = new boolean[5];
      booleanArray0[0] = false;
      booleanArray0[1] = false;
      booleanArray0[2] = false;
      booleanArray0[3] = false;
      booleanArray0[4] = false;
      boolean boolean2 = BooleanUtils.xor(booleanArray0);
      Integer integer0 = new Integer(116);
      Boolean boolean3 = new Boolean(true);
      boolean boolean4 = BooleanUtils.isTrue((Boolean) false);
      boolean boolean5 = BooleanUtils.toBoolean("off");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((Boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringOnOff(false);
      boolean boolean0 = BooleanUtils.toBoolean("off");
      boolean boolean1 = BooleanUtils.toBoolean(1759);
      int int0 = 1895;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match any specified value
      BooleanUtils.toBooleanObject(1895, 1759, 1759, 1759);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6339()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("3Y");
      Boolean boolean1 = BooleanUtils.toBooleanObject(", Length: 0");
      Integer integer0 = new Integer((-2525));
      Integer integer1 = new Integer((-113));
      Boolean boolean2 = BooleanUtils.toBooleanObject(integer1);
      Integer integer2 = Integer.getInteger(", Length: ");
      String string0 = BooleanUtils.toStringYesNo(true);
      boolean boolean3 = BooleanUtils.toBoolean("yes");
      int int0 = (-506);
      Integer integer3 = new Integer((-506));
      Boolean[] booleanArray0 = new Boolean[6];
      booleanArray0[0] = boolean2;
      booleanArray0[1] = null;
      booleanArray0[2] = null;
      booleanArray0[3] = boolean2;
      booleanArray0[4] = null;
      Boolean boolean4 = Boolean.FALSE;
      booleanArray0[5] = boolean4;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The array must not contain any null elements
      BooleanUtils.xor(booleanArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6862()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("off");
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean boolean1 = BooleanUtils.toBoolean("{}");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("0x", "Y>^:n@hp\u0005U/2", "{}", "{}");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8238()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("off");
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean boolean1 = BooleanUtils.toBoolean("{}");
      String string0 = "q>^:n@hp5v/2";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("0x", "q>^:n@hp5v/2", "{}", "{}");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4052()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("oN!f");
      Integer integer0 = new Integer((-435));
      Boolean boolean1 = BooleanUtils.toBooleanObject((Integer) null, (Integer) null, (Integer) null, integer0);
      String string0 = BooleanUtils.toStringYesNo(boolean1);
      int int0 = BooleanUtils.toInteger((Boolean) null, (-435), (-435), (-435));
      Boolean boolean2 = Boolean.TRUE;
      boolean boolean3 = BooleanUtils.isTrue(boolean2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((Boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2372()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringOnOff(true);
      Boolean boolean0 = BooleanUtils.toBooleanObject("on");
      String string1 = BooleanUtils.toStringYesNo(boolean0);
      String string2 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean1 = BooleanUtils.toBoolean_original("on");
      Boolean boolean2 = BooleanUtils.toBooleanObject(102, 102, 0, 0);
      Integer integer0 = new Integer(1241);
      Boolean boolean3 = BooleanUtils.toBooleanObject(false);
      boolean boolean4 = BooleanUtils.toBoolean("true", "true", "Array cannot be empty.");
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean boolean5 = BooleanUtils.toBoolean("true");
      Boolean boolean6 = BooleanUtils.toBooleanObject("CX", "true", "CX", "I#mW");
      boolean boolean7 = BooleanUtils.isTrue(boolean6);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((Boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test651()  throws Throwable  {
    try {
      String string0 = "ff";
      boolean boolean0 = BooleanUtils.toBoolean("ff");
      int int0 = 129;
      Integer integer0 = new Integer(129);
      Integer integer1 = new Integer(2649);
      Boolean boolean1 = BooleanUtils.toBooleanObject(integer0, integer1, integer0, integer0);
      Boolean boolean2 = BooleanUtils.toBooleanObject("ff");
      String string1 = BooleanUtils.toStringOnOff((Boolean) null);
      Boolean boolean3 = Boolean.valueOf("no");
      int int1 = BooleanUtils.toInteger(boolean3, 102, (-2753), 129);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match any specified value
      BooleanUtils.toBooleanObject(509, 102, (-1906), (-1906));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringOnOff(true);
      Boolean boolean0 = BooleanUtils.toBooleanObject("on");
      String string1 = BooleanUtils.toStringYesNo(boolean0);
      String string2 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean1 = BooleanUtils.toBoolean_original("on");
      Boolean boolean2 = BooleanUtils.toBooleanObject(102, 102, 0, 0);
      Integer integer0 = new Integer(1241);
      Integer integer1 = new Integer(0);
      Boolean boolean3 = BooleanUtils.toBooleanObject(integer0, integer0, integer0, integer1);
      boolean boolean4 = BooleanUtils.isFalse(boolean3);
      String string3 = BooleanUtils.toStringYesNo(boolean2);
      boolean boolean5 = BooleanUtils.toBoolean(boolean2);
      String string4 = BooleanUtils.toString(true, "true", "yes");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14519()  throws Throwable  {
    try {
      Boolean boolean0 = Boolean.FALSE;
      String string0 = BooleanUtils.toStringOnOff(boolean0);
      boolean boolean1 = BooleanUtils.toBoolean("O@");
      Integer integer0 = BooleanUtils.toIntegerObject(false);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("off", ";)E=o;&FPNLlyUFo%W", "O@", "Index: ");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2055()  throws Throwable  {
    try {
      int int0 = BooleanUtils.toInteger(true, 0, (-135));
      Boolean boolean0 = BooleanUtils.toBooleanObject(true);
      String string0 = BooleanUtils.toStringTrueFalse(true);
      Integer integer0 = new Integer((-357));
      Boolean boolean1 = BooleanUtils.toBooleanObject(integer0, integer0, integer0, integer0);
      boolean boolean2 = BooleanUtils.toBoolean("true");
      boolean boolean3 = BooleanUtils.toBoolean("]Hv'ek");
      String string1 = BooleanUtils.toStringYesNo(true);
      Integer integer1 = BooleanUtils.toIntegerObject(boolean1, integer0, integer0, (Integer) null);
      String string2 = BooleanUtils.toStringOnOff(true);
      boolean boolean4 = BooleanUtils.isNotTrue(boolean1);
      boolean boolean5 = BooleanUtils.toBoolean((Integer) null, (Integer) null, integer0);
      boolean boolean6 = new Boolean(true);
      Boolean boolean7 = Boolean.FALSE;
      Integer integer2 = BooleanUtils.toIntegerObject(boolean7);
      Boolean boolean8 = BooleanUtils.toBooleanObject(0, 0, 0, 0);
      boolean boolean9 = BooleanUtils.toBoolean("on");
      Integer integer3 = BooleanUtils.toIntegerObject(true, integer2, integer0);
      Boolean boolean10 = BooleanUtils.toBooleanObject("on", "on", "7w+PDltZTe", "Q,(6,~");
      String string3 = BooleanUtils.toString(boolean10, "The Array must not be null", "]Hv'ek", "Gw3M\r\"{4ujPP9W|]@");
      Integer integer4 = new Integer(2060);
      Boolean boolean11 = BooleanUtils.toBooleanObject(integer4);
      Boolean boolean12 = BooleanUtils.toBooleanObject(integer2);
      boolean boolean13 = BooleanUtils.toBoolean_original("true");
      Boolean boolean14 = BooleanUtils.toBooleanObject("Q,(6,~");
      boolean boolean15 = BooleanUtils.isFalse((Boolean) null);
      Integer integer5 = new Integer((-770));
      Integer integer6 = Integer.valueOf((-3117));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match any specified value
      BooleanUtils.toBooleanObject(integer0, integer5, integer6, integer5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test45()  throws Throwable  {
    try {
      Boolean boolean0 = null;
      String string0 = BooleanUtils.toStringTrueFalse((Boolean) null);
      int int0 = 978;
      boolean boolean1 = BooleanUtils.toBoolean(978);
      Boolean boolean2 = BooleanUtils.toBooleanObject(1250, 1250, 1250, 0);
      String string1 = BooleanUtils.toStringOnOff(boolean2);
      boolean boolean3 = BooleanUtils.toBoolean("<Qo");
      Boolean[] booleanArray0 = new Boolean[9];
      booleanArray0[0] = boolean2;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject((String) null, "W", "W", "F=S2a*Afv");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test37()  throws Throwable  {
    try {
      Boolean boolean0 = Boolean.TRUE;
      boolean boolean1 = BooleanUtils.isFalse(boolean0);
      String string0 = "}a";
      String string1 = BooleanUtils.toString(false, "}a", "}

public void test45()  throws Throwable  {
    try {
      Boolean boolean0 = null;
      String string0 = BooleanUtils.toStringTrueFalse((Boolean) null);
      int int0 = 978;
      boolean boolean1 = BooleanUtils.toBoolean(978);
      Boolean boolean2 = BooleanUtils.toBooleanObject(1250, 1250, 1250, 0);
      String string1 = BooleanUtils.toStringOnOff(boolean2);
      boolean boolean3 = BooleanUtils.toBoolean("<Qo");
      Boolean[] booleanArray0 = new Boolean[9];
      booleanArray0[0] = boolean2;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject((String) null, "W", "W", "F=S2a*Afv");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15366()  throws Throwable  {
    try {
      String string0 = "n";
      boolean boolean0 = BooleanUtils.toBoolean("n");
      boolean boolean1 = BooleanUtils.toBoolean_original("tbue");
      int int0 = 315;
      Integer integer0 = new Integer(315);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((Boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14520()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("n");
      boolean boolean1 = BooleanUtils.toBoolean_original("tbue");
      Integer integer0 = new Integer(315);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((Boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12230()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("}6o");
      String string0 = BooleanUtils.toString(true, "}

public void test3741()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("E-");
      Boolean boolean1 = BooleanUtils.toBooleanObject(95);
      Boolean boolean2 = BooleanUtils.toBooleanObject(95);
      String string0 = BooleanUtils.toStringOnOff(false);
      boolean boolean3 = BooleanUtils.toBoolean("O");
      BooleanUtils booleanUtils0 = new BooleanUtils();
      String string1 = BooleanUtils.toString(true, "O", (String) null);
      boolean boolean4 = BooleanUtils.toBoolean_original("B5D ");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject((String) null, "yes", "E-", "off");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test19()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("on");
      int int0 = BooleanUtils.toInteger(true);
      Boolean boolean1 = BooleanUtils.toBooleanObject("l!@pnZ AS:'M],M", "l!@pnZ AS:'M],M", "", "l!@pnZ AS:'M],M");
      boolean boolean2 = BooleanUtils.isNotFalse(boolean1);
      String string0 = "joXS(Fn RuVDjCO";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("on", " W${L*JBPJo}i", "The Integer did not match any specified value", "joXS(Fn RuVDjCO");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5284()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringTrueFalse(true);
      int int0 = new Integer((-2099));
      boolean boolean0 = BooleanUtils.toBoolean_original("true");
      boolean boolean1 = BooleanUtils.toBoolean(2638, 2638, (-1745));
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean boolean2 = BooleanUtils.toBoolean("true");
      Boolean boolean3 = BooleanUtils.toBooleanObject("Q9#C");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match any specified value
      BooleanUtils.toBooleanObject((-905), 2638, (-225), 197);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringTrueFalse(false);
      Integer integer0 = new Integer(114);
      Integer integer1 = BooleanUtils.toIntegerObject(true, integer0, (Integer) null);
      Boolean boolean0 = BooleanUtils.toBooleanObject(integer1);
      boolean boolean1 = BooleanUtils.isNotTrue(boolean0);
      int int0 = BooleanUtils.toInteger(false, 2638, (-2099));
      boolean boolean2 = BooleanUtils.toBoolean_original("false");
      boolean boolean3 = BooleanUtils.toBooleanDefaultIfNull(boolean0, false);
      boolean boolean4 = BooleanUtils.toBoolean(2638, 2638, (-1745));
      BooleanUtils booleanUtils0 = new BooleanUtils();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match any specified value
      BooleanUtils.toBooleanObject((-905), 2638, (-225), 197);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1423()  throws Throwable  {
    try {
      boolean boolean0 = true;
      Boolean boolean1 = Boolean.valueOf(true);
      boolean boolean2 = BooleanUtils.toBooleanDefaultIfNull(boolean1, false);
      Integer integer0 = new Integer((-702));
      String string0 = BooleanUtils.toStringOnOff(true);
      String string1 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean3 = BooleanUtils.toBoolean("true");
      Integer integer1 = new Integer(114);
      Integer integer2 = new Integer(2253);
      Integer integer3 = new Integer((-452));
      Integer integer4 = BooleanUtils.toIntegerObject(true, integer2, integer3);
      Boolean boolean4 = BooleanUtils.toBooleanObject(integer1);
      Boolean[] booleanArray0 = new Boolean[0];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // Array is empty
      BooleanUtils.xor(booleanArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1155()  throws Throwable  {
    try {
      Boolean boolean0 = Boolean.valueOf(true);
      boolean boolean1 = BooleanUtils.toBooleanDefaultIfNull(boolean0, false);
      Boolean boolean2 = BooleanUtils.toBooleanObject(false);
      String string0 = BooleanUtils.toStringYesNo(boolean0);
      Integer integer0 = new Integer((-2116));
      Integer integer1 = Integer.getInteger("m^T|XK%Gs`)[-p%", (-2116));
      Boolean boolean3 = BooleanUtils.toBooleanObject(integer0, integer0, integer0, integer1);
      boolean boolean4 = BooleanUtils.isNotTrue(boolean3);
      Boolean boolean5 = BooleanUtils.toBooleanObject(false);
      String string1 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean6 = BooleanUtils.toBoolean_original("yes");
      boolean boolean7 = BooleanUtils.toBoolean((-2116));
      boolean boolean8 = BooleanUtils.toBoolean_original("m^T|XK%Gs`)[-p%");
      Boolean boolean9 = new Boolean("lVb~=^mlvK");
      boolean boolean10 = BooleanUtils.isTrue(boolean2);
      Boolean boolean11 = Boolean.TRUE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("yes", "m^T|XK%Gs`)[-p%", "lVb~=^mlvK", "m^T|XK%Gs`)[-p%");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test155()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean(803);
      Boolean boolean1 = BooleanUtils.toBooleanObject("[%|1Cr_cjS");
      Integer integer0 = new Integer(548);
      Integer integer1 = BooleanUtils.toIntegerObject(true);
      Integer integer2 = BooleanUtils.toIntegerObject((Boolean) null, integer0, integer1, integer0);
      String string0 = BooleanUtils.toStringOnOff(true);
      String string1 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean2 = BooleanUtils.toBoolean("on");
      Integer integer3 = new Integer(548);
      Integer integer4 = BooleanUtils.toIntegerObject(true, integer3, integer2);
      Boolean boolean3 = BooleanUtils.toBooleanObject(integer4);
      Boolean boolean4 = BooleanUtils.toBooleanObject(803, 0, 548, 803);
      Boolean[] booleanArray0 = new Boolean[7];
      booleanArray0[0] = null;
      booleanArray0[1] = boolean3;
      booleanArray0[2] = null;
      booleanArray0[3] = boolean3;
      booleanArray0[4] = null;
      booleanArray0[5] = null;
      booleanArray0[6] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The array must not contain any null elements
      BooleanUtils.xor(booleanArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10934()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("}]H");
      boolean boolean1 = BooleanUtils.toBoolean_original("U-n");
      int int0 = 65;
      boolean boolean2 = BooleanUtils.toBoolean((-2961), 78, (-2961));
      String string0 = BooleanUtils.toStringTrueFalse(false);
      Boolean boolean3 = BooleanUtils.toBooleanObject((String) null);
      Boolean boolean4 = Boolean.valueOf(true);
      Boolean boolean5 = BooleanUtils.negate((Boolean) null);
      Boolean[] booleanArray0 = new Boolean[3];
      booleanArray0[0] = null;
      Boolean boolean6 = BooleanUtils.toBooleanObject("M9Oi?TRFz~HKV");
      booleanArray0[1] = null;
      booleanArray0[2] = boolean4;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The array must not contain any null elements
      BooleanUtils.xor(booleanArray0);
    }

public void test10524()  throws Throwable  {
    try {
      int int0 = 88;
      boolean boolean0 = BooleanUtils.toBoolean("The String did not match any specified value");
      Integer integer0 = new Integer(88);
      boolean boolean1 = BooleanUtils.toBoolean("p98FpG:07%,6J&");
      boolean boolean2 = BooleanUtils.toBoolean_original("U-n");
      int int1 = 65;
      boolean boolean3 = BooleanUtils.toBoolean(88, 88, 65);
      String string0 = BooleanUtils.toStringTrueFalse(true);
      Boolean[] booleanArray0 = new Boolean[2];
      Boolean boolean4 = BooleanUtils.toBooleanObject((String) null);
      booleanArray0[0] = null;
      Boolean boolean5 = Boolean.valueOf(false);
      Boolean boolean6 = BooleanUtils.negate(boolean5);
      booleanArray0[1] = boolean6;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The array must not contain any null elements
      BooleanUtils.xor(booleanArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11364()  throws Throwable  {
    try {
      Boolean boolean0 = new Boolean("no");
      String string0 = BooleanUtils.toStringTrueFalse(boolean0);
      boolean boolean1 = BooleanUtils.toBoolean("Q&");
      Integer integer0 = new Integer((-3084));
      boolean boolean2 = BooleanUtils.toBoolean(";t|");
      String string1 = "F\\K`4MeG";
      boolean boolean3 = BooleanUtils.toBoolean_original("FK`4MeG");
      boolean boolean4 = BooleanUtils.toBoolean_original("on");
      boolean boolean5 = BooleanUtils.toBoolean((String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("{}", "no", ";t|", (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10834()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringOnOff(true);
      String string1 = ">tBU";
      boolean boolean0 = BooleanUtils.toBoolean("on");
      boolean boolean1 = BooleanUtils.toBoolean("true");
      Boolean boolean2 = new Boolean("on");
      boolean boolean3 = BooleanUtils.toBoolean(" is not a valid number.");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject(">tBU", "xzP'xll,(4sl]pk$;", "true", "`mV#&aXyrW_pjQZ|l'");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7213()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean0 = BooleanUtils.toBoolean("n");
      String string1 = "#E/+";
      boolean boolean1 = BooleanUtils.toBoolean("#E/+");
      Boolean boolean2 = new Boolean("#E/+");
      boolean boolean3 = BooleanUtils.toBoolean("true");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("n", "#E/+", "#E/+", "true");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test101()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringYesNo(true);
      boolean boolean0 = BooleanUtils.toBoolean("yes");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("yes", "T|TJc<#iH$_E@", "T|TJc<#iH$_E@", "0w@lE=vQ*Y5e");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1215()  throws Throwable  {
    try {
      boolean boolean0 = false;
      String string0 = BooleanUtils.toString(false, "&IW", "&IW");
      String string1 = BooleanUtils.toStringOnOff(false);
      Boolean boolean1 = Boolean.valueOf("off");
      Integer integer0 = BooleanUtils.toIntegerObject(false);
      String string2 = BooleanUtils.toString(false, "/XVN{oG", "J4Oml$<*Qiu;` v");
      boolean boolean2 = BooleanUtils.toBoolean_original("&IW");
      Boolean[] booleanArray0 = new Boolean[2];
      booleanArray0[1] = boolean1;
      boolean boolean3 = BooleanUtils.toBoolean((-2464));
      Boolean boolean4 = BooleanUtils.toBooleanObject("J4Oml$<*Qiu;` v");
      boolean boolean5 = BooleanUtils.toBoolean_original("fals");
      int int0 = BooleanUtils.toInteger(false);
      Integer integer1 = new Integer((-3137));
      Boolean boolean6 = BooleanUtils.toBooleanObject(integer0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The array must not contain any null elements
      BooleanUtils.xor(booleanArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test15272()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("oZ");
      boolean boolean1 = true;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("Of?CiP[d#I?@a^o$b", "oZ", "oZ", "oZ");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11864()  throws Throwable  {
    try {
      int int0 = BooleanUtils.toInteger(false);
      Boolean boolean0 = Boolean.valueOf("Y~e");
      String string0 = BooleanUtils.toStringTrueFalse(boolean0);
      boolean boolean1 = BooleanUtils.toBoolean("Y~e");
      boolean boolean2 = true;
      String string1 = BooleanUtils.toStringOnOff(true);
      boolean boolean3 = BooleanUtils.toBoolean("on");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("off", "false", "c/)|", "I&va$-%");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5744()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("E");
      Boolean boolean1 = BooleanUtils.toBooleanObject("E");
      Boolean boolean2 = new Boolean("E");
      boolean boolean3 = BooleanUtils.toBoolean("yes");
      boolean boolean4 = BooleanUtils.toBoolean_original("&u^s");
      Boolean[] booleanArray0 = new Boolean[7];
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The array must not contain any null elements
      BooleanUtils.xor(booleanArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test325()  throws Throwable  {
    try {
      Integer integer0 = BooleanUtils.toIntegerObject(true);
      boolean boolean0 = false;
      String string0 = BooleanUtils.toStringOnOff(false);
      boolean boolean1 = BooleanUtils.toBoolean("off");
      boolean boolean2 = false;
      String string1 = "";
      String string2 = BooleanUtils.toString(false, "", "off");
      String string3 = BooleanUtils.toStringOnOff(false);
      BooleanUtils booleanUtils0 = new BooleanUtils();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("", "off", "I", "9~vw-x-T@G/2Fj.2j~N");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test49()  throws Throwable  {
    try {
      Integer integer0 = BooleanUtils.toIntegerObject(false);
      Integer integer1 = BooleanUtils.toIntegerObject(false, integer0, integer0);
      Integer integer2 = new Integer(0);
      Integer integer3 = new Integer((-719));
      Boolean boolean0 = BooleanUtils.toBooleanObject(integer1, integer2, integer0, integer3);
      Boolean boolean1 = BooleanUtils.toBooleanObject(true);
      Integer integer4 = BooleanUtils.toIntegerObject(true);
      boolean boolean2 = BooleanUtils.toBoolean(boolean0);
      String string0 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean3 = BooleanUtils.toBoolean("true");
      Boolean boolean4 = Boolean.valueOf(true);
      String string1 = BooleanUtils.toStringYesNo(boolean4);
      boolean boolean5 = BooleanUtils.toBoolean("true", "true", "");
      Boolean boolean6 = BooleanUtils.negate(boolean1);
      boolean boolean7 = BooleanUtils.isNotTrue(boolean0);
      BooleanUtils booleanUtils0 = new BooleanUtils();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("true", "", "", (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7()  throws Throwable  {
    try {
      Integer integer0 = BooleanUtils.toIntegerObject(true);
      boolean boolean0 = true;
      String string0 = BooleanUtils.toStringOnOff(true);
      boolean boolean1 = BooleanUtils.toBoolean("on");
      boolean boolean2 = false;
      String string1 = "";
      String string2 = BooleanUtils.toString(false, "", "on");
      String string3 = BooleanUtils.toStringOnOff(false);
      BooleanUtils booleanUtils0 = new BooleanUtils();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("", "on", "I", "9~vw-x-T@G/2Fj.2j~N");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}