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

public class FailingTests {

public void test19777()  throws Throwable  {
    try {
      Boolean boolean0 = BooleanUtils.toBooleanObject("");
      String string0 = BooleanUtils.toStringOnOff((Boolean) null);
      String string1 = "The Integer did not match either specified value";
      boolean boolean1 = BooleanUtils.toBoolean(">|[8iyRe eAZv");
      Boolean boolean2 = BooleanUtils.toBooleanObject(Integer.MAX_VALUE);
      boolean boolean3 = BooleanUtils.isNotTrue(boolean2);
      boolean boolean4 = BooleanUtils.toBoolean_original("true");
      int int0 = 0;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean((-1224), 110, 110);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12372()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("tre");
      Boolean boolean1 = Boolean.FALSE;
      boolean boolean2 = BooleanUtils.toBoolean((String) null);
      boolean boolean3 = BooleanUtils.isTrue(boolean1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("tre", ")wtQRg~PE?r=*%", "Index: ");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2455()  throws Throwable  {
    try {
      String string0 = null;
      boolean boolean0 = BooleanUtils.toBoolean((String) null);
      Boolean boolean1 = BooleanUtils.toBooleanObject("");
      String string1 = BooleanUtils.toStringOnOff((Boolean) null);
      String string2 = "The Integer did not match either specified value";
      boolean boolean2 = BooleanUtils.toBoolean(">|[8iyRe eAZv");
      Boolean boolean3 = BooleanUtils.toBooleanObject(Integer.MAX_VALUE);
      boolean boolean4 = BooleanUtils.isNotTrue(boolean3);
      boolean boolean5 = BooleanUtils.toBoolean_original("true");
      int int0 = 0;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean((-1224), 110, 110);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test811()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean((String) null);
      Boolean boolean1 = BooleanUtils.toBooleanObject("");
      String string0 = BooleanUtils.toStringOnOff((Boolean) null);
      String string1 = "The Integer did not match either specified value";
      boolean boolean2 = BooleanUtils.toBoolean("The Integer did not match either specified value");
      boolean boolean3 = BooleanUtils.isNotTrue((Boolean) null);
      boolean boolean4 = BooleanUtils.toBoolean_original("");
      boolean boolean5 = BooleanUtils.toBoolean((-1224), 0, (-1224));
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean boolean6 = BooleanUtils.toBoolean("{}");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean((-1224), 0, 3272);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test56()  throws Throwable  {
    try {
      String string0 = null;
      boolean boolean0 = BooleanUtils.toBoolean((String) null);
      Boolean boolean1 = BooleanUtils.toBooleanObject("");
      String string1 = BooleanUtils.toStringOnOff((Boolean) null);
      String string2 = "The Integer did not match either specified value";
      boolean boolean2 = BooleanUtils.toBoolean("The Integer did not match either specified value");
      boolean boolean3 = BooleanUtils.isNotTrue((Boolean) null);
      String string3 = "";
      boolean boolean4 = BooleanUtils.toBoolean_original("");
      boolean boolean5 = BooleanUtils.toBoolean((-1224), 0, (-1224));
      BooleanUtils booleanUtils0 = new BooleanUtils();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean((-1224), 0, 3272);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test38()  throws Throwable  {
    try {
      boolean[] booleanArray0 = new boolean[1];
      booleanArray0[0] = false;
      boolean boolean0 = BooleanUtils.xor(booleanArray0);
      String string0 = BooleanUtils.toStringOnOff(false);
      String string1 = BooleanUtils.toStringOnOff(true);
      boolean boolean1 = BooleanUtils.toBoolean("J1u!");
      Integer integer0 = BooleanUtils.toIntegerObject((Boolean) false);
      String string2 = "";
      Boolean boolean2 = BooleanUtils.toBooleanObject("on", "off", "on", "");
      String string3 = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("off", "J1u!", "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("defects4j.instrumentation.enabled");
      boolean[] booleanArray0 = new boolean[7];
      booleanArray0[0] = false;
      booleanArray0[1] = false;
      booleanArray0[2] = true;
      booleanArray0[3] = false;
      booleanArray0[4] = true;
      booleanArray0[5] = false;
      booleanArray0[6] = false;
      boolean boolean1 = BooleanUtils.xor(booleanArray0);
      boolean boolean2 = BooleanUtils.isNotFalse((Boolean) true);
      Integer integer0 = BooleanUtils.toIntegerObject(true);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("defects4j.instrumentation.enabled", "The String did not match any specified value", "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24125()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("tQue");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(14, 2279, 111);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3405()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("nK");
      String string0 = BooleanUtils.toStringOnOff(true);
      Boolean boolean1 = Boolean.valueOf(false);
      int int0 = BooleanUtils.toInteger(boolean1, 570, 570, (-2272));
      boolean boolean2 = BooleanUtils.toBoolean_original("7N");
      boolean boolean3 = BooleanUtils.toBoolean("7N");
      Integer integer0 = new Integer((-2272));
      Integer integer1 = new Integer((-2272));
      Integer integer2 = new Integer((-108));
      Integer integer3 = BooleanUtils.toIntegerObject(boolean1, integer1, integer2, integer1);
      Integer integer4 = new Integer((-2272));
      Integer integer5 = new Integer(3271);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(integer3, integer4, integer5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test352()  throws Throwable  {
    try {
      Boolean boolean0 = BooleanUtils.toBooleanObject("kp$An':S:5b");
      boolean boolean1 = BooleanUtils.toBoolean_original("nK");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("lU'T", " is not a valid number.", " is not a valid number.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6427()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringTrueFalse(false);
      boolean boolean0 = BooleanUtils.toBoolean_original("O?(");
      boolean boolean1 = BooleanUtils.toBoolean("tTlU");
      int int0 = 2847;
      Integer integer0 = new Integer(2847);
      int int1 = BooleanUtils.toInteger(false);
      boolean boolean2 = BooleanUtils.toBoolean_original("-0x");
      Boolean boolean3 = BooleanUtils.toBooleanObject("tTlU");
      Boolean boolean4 = BooleanUtils.toBooleanObject("{}");
      Boolean boolean5 = BooleanUtils.negate((Boolean) null);
      Integer integer1 = new Integer(0);
      Integer integer2 = new Integer(0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean((Integer) null, integer2, integer2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12292()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original(";>");
      boolean boolean1 = BooleanUtils.toBoolean(";>");
      Boolean boolean2 = BooleanUtils.toBooleanObject(";>");
      String string0 = BooleanUtils.toString((Boolean) null, ";>", (String) null, "_,su!(V>&\"iU");
      boolean boolean3 = BooleanUtils.toBoolean_original("_,su!(V>&\"iU");
      boolean boolean4 = BooleanUtils.isNotFalse((Boolean) null);
      Integer integer0 = new Integer(1486);
      Boolean boolean5 = BooleanUtils.toBooleanObject(integer0, integer0, integer0, integer0);
      String string1 = BooleanUtils.toStringOnOff(boolean5);
      boolean boolean6 = BooleanUtils.toBoolean_original("on");
      boolean boolean7 = BooleanUtils.toBoolean(";>");
      boolean boolean8 = BooleanUtils.toBoolean(1486);
      Integer integer1 = new Integer(2);
      Integer integer2 = new Integer(987);
      Integer integer3 = new Integer(2);
      Integer integer4 = new Integer(2);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(integer2, integer3, integer4);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12348()  throws Throwable  {
    try {
      Integer integer0 = Integer.getInteger("!|fRI-~WW)SYC!i");
      Integer integer1 = Integer.getInteger("WC8", 84);
      boolean boolean0 = BooleanUtils.toBoolean_original("!|fRI-~WW)SYC!i");
      int int0 = BooleanUtils.toInteger(false, 84, 84);
      Boolean boolean1 = Boolean.TRUE;
      Boolean boolean2 = BooleanUtils.toBooleanObject(84);
      boolean boolean3 = BooleanUtils.isFalse(boolean2);
      String string0 = BooleanUtils.toStringOnOff(false);
      boolean boolean4 = BooleanUtils.toBoolean("WC8");
      boolean boolean5 = BooleanUtils.toBoolean_original("true");
      String string1 = BooleanUtils.toStringOnOff(false);
      boolean boolean6 = BooleanUtils.toBoolean("8`");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("$@&\"sOkJ", "Ozc[[<bH2vJK){}Y}B", "off");
    }

public void test12020()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("PD");
      Integer integer0 = BooleanUtils.toIntegerObject(false);
      boolean boolean1 = BooleanUtils.toBoolean_original("A blank string is not a valid number");
      int int0 = 120;
      Boolean boolean2 = BooleanUtils.toBooleanObject(120);
      Integer integer1 = new Integer(120);
      Boolean boolean3 = new Boolean(true);
      String string0 = BooleanUtils.toStringYesNo(boolean3);
      Boolean boolean4 = BooleanUtils.toBooleanObject((-1153));
      String string1 = "`8<\\Tz";
      boolean boolean5 = BooleanUtils.toBoolean("`8<Tz");
      String string2 = BooleanUtils.toString(true, "yes", "PD");
      Boolean boolean6 = BooleanUtils.toBooleanObject((-1155));
      boolean boolean7 = BooleanUtils.toBoolean("a blank string is not a valid number");
      Boolean boolean8 = new Boolean("yes");
      boolean boolean9 = BooleanUtils.toBoolean_original("yes");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("`8<Tz", "A blank string is not a valid number", "yes");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test586()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("8FY,xR<lSp&7]U");
      boolean boolean1 = BooleanUtils.toBoolean_original("+=?$");
      int int0 = (-929);
      Integer integer0 = new Integer((-929));
      Boolean boolean2 = BooleanUtils.toBooleanObject(integer0);
      boolean boolean3 = BooleanUtils.isTrue(boolean2);
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean boolean4 = BooleanUtils.toBoolean((String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(3, (-2042), (-2042));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2858()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean((-233));
      Boolean boolean1 = BooleanUtils.toBooleanObject("");
      boolean boolean2 = BooleanUtils.isFalse((Boolean) null);
      boolean boolean3 = BooleanUtils.isNotFalse((Boolean) null);
      boolean boolean4 = BooleanUtils.isTrue((Boolean) null);
      boolean boolean5 = BooleanUtils.toBoolean_original("i975]=nZ15q17t]");
      Boolean boolean6 = Boolean.valueOf((String) null);
      boolean boolean7 = BooleanUtils.isFalse(boolean6);
      boolean boolean8 = BooleanUtils.toBoolean("-0x");
      Boolean boolean9 = Boolean.valueOf("1b$e%TlgpCje5W4|EY");
      int int0 = (-233);
      Integer integer0 = new Integer((-233));
      Integer integer1 = Integer.getInteger("i975]=nZ15q17t]");
      Integer integer2 = new Integer((-1281));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(integer2, integer0, integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1258()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean((-233));
      Boolean boolean1 = BooleanUtils.toBooleanObject("");
      boolean boolean2 = BooleanUtils.isFalse((Boolean) null);
      boolean boolean3 = BooleanUtils.isNotFalse((Boolean) null);
      boolean boolean4 = BooleanUtils.isTrue((Boolean) null);
      boolean boolean5 = BooleanUtils.toBoolean("O-Y0DchSqbF", "O-Y0DchSqbF", "R{Es{");
      String string0 = "xUXD";
      boolean boolean6 = BooleanUtils.toBoolean("xUXD");
      Integer integer0 = new Integer(0);
      Integer integer1 = new Integer(0);
      Integer integer2 = new Integer(579);
      // Declared exception: java.lang.NumberFormatException
      // For input string: \"w^.Why'eHN;qK4tRaR\"
      Integer.valueOf("w^.Why'eHN;qK4tRaR");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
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

  @Test(timeout = 4000)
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

  @Test(timeout = 4000)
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

  @Test(timeout = 4000)
  public void test2()  throws Throwable  {
    try {
      Integer integer0 = BooleanUtils.toIntegerObject(false);
      Boolean boolean0 = Boolean.FALSE;
      boolean boolean1 = BooleanUtils.isNotTrue(boolean0);
      int int0 = 574;
      boolean boolean2 = BooleanUtils.toBoolean(0, 0, 574);
      Boolean boolean3 = Boolean.TRUE;
      boolean boolean4 = BooleanUtils.isFalse(boolean3);
      String string0 = BooleanUtils.toStringOnOff(true);
      String string1 = BooleanUtils.toStringTrueFalse(false);
      String string2 = BooleanUtils.toString(false, "!.1wKFDTuC", "!.1wKFDTuC");
      String string3 = BooleanUtils.toStringTrueFalse(false);
      boolean boolean5 = BooleanUtils.toBoolean_original(">#}f\"&zKw6UF5");
      Boolean boolean6 = BooleanUtils.toBooleanObject(true);
      boolean boolean7 = BooleanUtils.isNotFalse((Boolean) null);
      boolean boolean8 = BooleanUtils.isTrue(boolean0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(574, 0, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test2_dup1()  throws Throwable  {
    try {
      Integer integer0 = BooleanUtils.toIntegerObject(false);
      Boolean boolean0 = Boolean.FALSE;
      boolean boolean1 = BooleanUtils.isNotTrue(boolean0);
      int int0 = 574;
      boolean boolean2 = BooleanUtils.toBoolean(0, 0, 574);
      Boolean boolean3 = Boolean.TRUE;
      boolean boolean4 = BooleanUtils.isFalse(boolean3);
      String string0 = BooleanUtils.toStringOnOff(true);
      String string1 = BooleanUtils.toStringTrueFalse(false);
      String string2 = BooleanUtils.toString(false, "!.1wKFDTuC", "!.1wKFDTuC");
      String string3 = BooleanUtils.toStringTrueFalse(false);
      boolean boolean5 = BooleanUtils.toBoolean_original(">#}f\"&zKw6UF5");
      Boolean boolean6 = BooleanUtils.toBooleanObject(true);
      boolean boolean7 = BooleanUtils.isNotFalse((Boolean) null);
      boolean boolean8 = BooleanUtils.isTrue(boolean0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(574, 0, 0);
    }

public void test90()  throws Throwable  {
    try {
      Boolean boolean0 = null;
      boolean boolean1 = BooleanUtils.toBoolean((Boolean) null);
      boolean boolean2 = BooleanUtils.toBoolean("on");
      String string0 = BooleanUtils.toStringOnOff(false);
      Integer integer0 = new Integer((-549));
      Integer integer1 = new Integer((-585));
      Integer integer2 = BooleanUtils.toIntegerObject((Boolean) null, integer0, integer1, integer1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("k`xi`EcMECeIx9", "1#<=V{ir'7*Vn2q-nD", "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test38()  throws Throwable  {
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
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8_dup1()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringTrueFalse(false);
      boolean boolean0 = BooleanUtils.toBoolean(83, 83, 83);
      Boolean boolean1 = new Boolean("");
      String string1 = BooleanUtils.toString(boolean1, "off", "yes", "r5+IFJL4Fm");
      String string2 = BooleanUtils.toString(false, "", "false");
      String string3 = BooleanUtils.toStringYesNo(boolean1);
      int int0 = BooleanUtils.toInteger(true, 4433, 83);
      int int1 = BooleanUtils.toInteger(false);
      boolean boolean2 = BooleanUtils.toBoolean_original("The Array must not be null");
      Integer integer0 = BooleanUtils.toIntegerObject(true);
      String string4 = BooleanUtils.toStringYesNo(false);
      Integer integer1 = new Integer(1234);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(integer1, integer0, integer0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4()  throws Throwable  {
    try {
      Integer integer0 = new Integer((-612));
      Integer integer1 = new Integer((-612));
      Integer integer2 = new Integer((-1417));
      Integer integer3 = BooleanUtils.toIntegerObject(true, integer2, integer1);
      boolean boolean0 = BooleanUtils.toBoolean(integer0, integer1, integer3);
      Boolean boolean1 = BooleanUtils.toBooleanObject(integer1);
      Boolean boolean2 = BooleanUtils.negate(boolean1);
      int int0 = BooleanUtils.toInteger(true);
      boolean boolean3 = BooleanUtils.toBoolean("");
      String string0 = BooleanUtils.toString(boolean1, "S`m", "S`m", "");
      boolean[] booleanArray0 = new boolean[4];
      booleanArray0[0] = true;
      booleanArray0[1] = true;
      booleanArray0[2] = true;
      booleanArray0[3] = true;
      boolean boolean4 = BooleanUtils.xor(booleanArray0);
      Integer integer4 = BooleanUtils.toIntegerObject(true);
      boolean boolean5 = BooleanUtils.toBoolean("");
      String string1 = BooleanUtils.toStringYesNo(boolean1);
      Integer integer5 = new Integer((-1417));
      Boolean boolean6 = BooleanUtils.toBooleanObject(integer5);
      Boolean boolean7 = BooleanUtils.toBooleanObject("");
      String string2 = BooleanUtils.toStringYesNo((Boolean) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("AYu|I~", "|s", "-@erhp:gC");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17843()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("uN");
      boolean boolean1 = BooleanUtils.toBoolean_original("Gu&+-~E;");
      Integer integer0 = new Integer(924);
      Integer integer1 = new Integer(3251);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean((Integer) null, integer0, integer1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1171()  throws Throwable  {
    try {
      Integer integer0 = new Integer(533);
      Boolean boolean0 = BooleanUtils.toBooleanObject(integer0);
      Integer integer1 = BooleanUtils.toIntegerObject(boolean0, integer0, integer0, integer0);
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean[] booleanArray0 = new boolean[3];
      booleanArray0[0] = false;
      booleanArray0[1] = true;
      booleanArray0[2] = false;
      boolean boolean1 = BooleanUtils.xor(booleanArray0);
      boolean boolean2 = BooleanUtils.toBoolean("PxfT");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean((-348), (-3446), 89);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3380()  throws Throwable  {
    try {
      int int0 = BooleanUtils.toInteger(true);
      boolean boolean0 = BooleanUtils.toBoolean_original("");
      int int1 = 893;
      Boolean boolean1 = BooleanUtils.toBooleanObject(893);
      String string0 = "On/>";
      boolean boolean2 = BooleanUtils.toBoolean_original("On/>");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("On/>", "W7HMAoEOPhc", ")");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original((String) null);
      Boolean boolean1 = BooleanUtils.negate((Boolean) null);
      int int0 = BooleanUtils.toInteger(false, 70, 70);
      Boolean boolean2 = BooleanUtils.toBooleanObject((-962));
      int int1 = BooleanUtils.toInteger((Boolean) null, 953, (-962), 70);
      Integer integer0 = new Integer(953);
      Boolean boolean3 = BooleanUtils.toBooleanObject(integer0, integer0, integer0, integer0);
      String string0 = null;
      String string1 = BooleanUtils.toString(false, (String) null, (String) null);
      Boolean boolean4 = BooleanUtils.toBooleanObject(68);
      String string2 = BooleanUtils.toStringOnOff(boolean4);
      Integer integer1 = new Integer(68);
      Integer integer2 = new Integer(0);
      Integer integer3 = BooleanUtils.toIntegerObject(false, integer1, integer2);
      String string3 = BooleanUtils.toStringOnOff(false);
      boolean boolean5 = BooleanUtils.toBoolean_original("");
      boolean boolean6 = BooleanUtils.toBoolean(3439, 854, 3439);
      String string4 = BooleanUtils.toStringYesNo(true);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(953, 3439, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17984()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test82()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("IeFW");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("IeFW", "|wVv~K3U}F|?XJFp>Tc", "");
    }

public void test60_dup1()  throws Throwable  {
    try {
      Boolean boolean0 = Boolean.valueOf(true);
      Integer integer0 = BooleanUtils.toIntegerObject(boolean0);
      Boolean boolean1 = BooleanUtils.toBooleanObject(integer0);
      boolean boolean2 = BooleanUtils.toBoolean(boolean1);
      boolean boolean3 = BooleanUtils.toBoolean("no");
      Integer integer1 = BooleanUtils.toIntegerObject(boolean1);
      Integer integer2 = new Integer(1662);
      Integer integer3 = new Integer(69);
      Integer integer4 = BooleanUtils.toIntegerObject(false, integer2, integer3);
      Boolean boolean4 = BooleanUtils.toBooleanObject(integer4);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(1662, 0, 69);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20()  throws Throwable  {
    try {
      Integer integer0 = BooleanUtils.toIntegerObject(false);
      String string0 = BooleanUtils.toStringOnOff(false);
      boolean boolean0 = BooleanUtils.toBoolean(1234);
      Boolean boolean1 = BooleanUtils.toBooleanObject("off");
      boolean boolean2 = BooleanUtils.isFalse(boolean1);
      boolean boolean3 = BooleanUtils.toBoolean("off");
      int int0 = BooleanUtils.toInteger(boolean1, 1234, 1315, 1315);
      Boolean boolean4 = BooleanUtils.toBooleanObject("}b{>?hA*{Ln;%+.jb");
      Integer integer1 = BooleanUtils.toIntegerObject((Boolean) null);
      int int1 = BooleanUtils.toInteger(true);
      Boolean[] booleanArray0 = new Boolean[6];
      booleanArray0[0] = boolean1;
      booleanArray0[1] = null;
      booleanArray0[2] = boolean1;
      booleanArray0[3] = boolean1;
      booleanArray0[4] = null;
      booleanArray0[5] = boolean1;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The array must not contain any null elements
      BooleanUtils.xor(booleanArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test10()  throws Throwable  {
    try {
      int int0 = BooleanUtils.toInteger(true);
      Boolean boolean0 = BooleanUtils.toBooleanObject(false);
      Boolean boolean1 = BooleanUtils.negate(boolean0);
      Boolean boolean2 = BooleanUtils.negate(boolean1);
      Integer integer0 = BooleanUtils.toIntegerObject(boolean2);
      Boolean boolean3 = BooleanUtils.toBooleanObject(integer0);
      Boolean boolean4 = BooleanUtils.toBooleanObject("");
      boolean boolean5 = BooleanUtils.toBoolean("", "", "");
      boolean boolean6 = BooleanUtils.isFalse(boolean3);
      boolean boolean7 = BooleanUtils.toBoolean(" C%rf=O");
      boolean boolean8 = BooleanUtils.isNotFalse(boolean1);
      Boolean boolean9 = BooleanUtils.toBooleanObject(true);
      boolean boolean10 = BooleanUtils.toBoolean(0);
      String string0 = BooleanUtils.toStringYesNo(false);
      Boolean boolean11 = BooleanUtils.toBooleanObject(1);
      Boolean boolean12 = BooleanUtils.toBooleanObject(46);
      Boolean boolean13 = new Boolean(false);
      boolean boolean14 = BooleanUtils.toBoolean(boolean13);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("", (String) null, "The array must not contain any null elements");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test2()  throws Throwable  {
    try {
      boolean[] booleanArray0 = new boolean[8];
      booleanArray0[0] = false;
      booleanArray0[1] = true;
      booleanArray0[2] = true;
      booleanArray0[3] = true;
      booleanArray0[4] = false;
      booleanArray0[5] = false;
      booleanArray0[6] = true;
      booleanArray0[7] = true;
      boolean boolean0 = BooleanUtils.xor(booleanArray0);
      String string0 = BooleanUtils.toString(true, (String) null, (String) null);
      boolean boolean1 = BooleanUtils.toBoolean(115, 115, 78);
      Integer integer0 = new Integer(10);
      boolean boolean2 = BooleanUtils.toBoolean(integer0, (Integer) null, integer0);
      boolean boolean3 = BooleanUtils.toBoolean_original((String) null);
      String string1 = BooleanUtils.toString(true, (String) null, "");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("f\"~", "}P", (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10()  throws Throwable  {
    try {
      int int0 = BooleanUtils.toInteger(true);
      Boolean boolean0 = BooleanUtils.toBooleanObject(false);
      Boolean boolean1 = BooleanUtils.negate(boolean0);
      Boolean boolean2 = BooleanUtils.negate(boolean1);
      Integer integer0 = BooleanUtils.toIntegerObject(boolean2);
      Boolean boolean3 = BooleanUtils.toBooleanObject(integer0);
      Boolean boolean4 = BooleanUtils.toBooleanObject("");
      boolean boolean5 = BooleanUtils.toBoolean("", "", "");
      boolean boolean6 = BooleanUtils.isFalse(boolean3);
      boolean boolean7 = BooleanUtils.toBoolean(" C%rf=O");
      boolean boolean8 = BooleanUtils.isNotFalse(boolean1);
      Boolean boolean9 = BooleanUtils.toBooleanObject(true);
      boolean boolean10 = BooleanUtils.toBoolean(0);
      String string0 = BooleanUtils.toStringYesNo(false);
      Boolean boolean11 = BooleanUtils.toBooleanObject(1);
      Boolean boolean12 = BooleanUtils.toBooleanObject(46);
      Boolean boolean13 = new Boolean(false);
      boolean boolean14 = BooleanUtils.toBoolean(boolean13);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("", (String) null, "The array must not contain any null elements");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2_dup2()  throws Throwable  {
    try {
      boolean[] booleanArray0 = new boolean[8];
      booleanArray0[0] = false;
      booleanArray0[1] = true;
      booleanArray0[2] = true;
      booleanArray0[3] = true;
      booleanArray0[4] = false;
      booleanArray0[5] = false;
      booleanArray0[6] = true;
      booleanArray0[7] = true;
      boolean boolean0 = BooleanUtils.xor(booleanArray0);
      String string0 = BooleanUtils.toString(true, (String) null, (String) null);
      boolean boolean1 = BooleanUtils.toBoolean(115, 115, 78);
      Integer integer0 = new Integer(10);
      boolean boolean2 = BooleanUtils.toBoolean(integer0, (Integer) null, integer0);
      boolean boolean3 = BooleanUtils.toBoolean_original((String) null);
      String string1 = BooleanUtils.toString(true, (String) null, "");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("f\"~", "}P", (String) null);
    }

public void test11661()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1138()  throws Throwable  {
    try {
      Integer integer0 = new Integer(0);
      Boolean boolean0 = BooleanUtils.toBooleanObject(integer0);
      Integer integer1 = new Integer(4239);
      Integer integer2 = new Integer(0);
      boolean boolean1 = BooleanUtils.toBoolean(integer0, integer1, integer2);
      Boolean boolean2 = BooleanUtils.toBooleanObject(integer2, integer2, integer2, integer0);
      String string0 = BooleanUtils.toStringYesNo(true);
      boolean boolean3 = BooleanUtils.toBoolean_original("yes");
      Integer integer3 = BooleanUtils.toIntegerObject(true);
      boolean boolean4 = BooleanUtils.toBoolean(2286);
      Integer integer4 = new Integer(4239);
      Boolean boolean5 = BooleanUtils.toBooleanObject(true);
      Integer integer5 = BooleanUtils.toIntegerObject(boolean5, integer4, integer0, integer0);
      Boolean boolean6 = BooleanUtils.toBooleanObject("");
      Boolean boolean7 = BooleanUtils.toBooleanObject(0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(1117, 102, 5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13()  throws Throwable  {
    try {
      Boolean boolean0 = BooleanUtils.toBooleanObject(0);
      boolean boolean1 = BooleanUtils.isNotFalse(boolean0);
      int int0 = BooleanUtils.toInteger(true, 0, 0);
      boolean boolean2 = BooleanUtils.isFalse(boolean0);
      String string0 = "`6KR0#aEqN8\"[ ";
      String string1 = BooleanUtils.toString(true, "`6KR0#aEqN8\"[ ", "`6KR0#aEqN8\"[ ");
      boolean boolean3 = true;
      Integer integer0 = BooleanUtils.toIntegerObject(true);
      boolean boolean4 = BooleanUtils.toBoolean_original(", '");
      boolean boolean5 = true;
      Integer integer1 = BooleanUtils.toIntegerObject(true);
      int int1 = (-867);
      boolean boolean6 = BooleanUtils.toBoolean((-867));
      Integer integer2 = new Integer(0);
      Integer integer3 = BooleanUtils.toIntegerObject(boolean0, integer2, integer0, integer1);
      Boolean boolean7 = BooleanUtils.toBooleanObject("`6KR0#aEqN8\"[ ");
      Boolean boolean8 = BooleanUtils.toBooleanObject(0);
      int int2 = 1448;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(1448, 0, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11()  throws Throwable  {
    try {
      Boolean boolean0 = new Boolean(false);
      int int0 = BooleanUtils.toInteger(boolean0, 116, 116, 509);
      boolean boolean1 = BooleanUtils.toBoolean("off");
      String string0 = BooleanUtils.toStringOnOff(boolean0);
      boolean boolean2 = BooleanUtils.toBoolean(116);
      Integer integer0 = new Integer(116);
      Integer integer1 = new Integer(116);
      Boolean boolean3 = BooleanUtils.toBooleanObject(integer0, integer1, integer0, integer0);
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean boolean4 = BooleanUtils.toBoolean("false");
      boolean boolean5 = BooleanUtils.toBoolean("off", "off", "iYVV_pdIS:Ib&!yWH");
      int int1 = 0;
      boolean boolean6 = BooleanUtils.toBoolean(0, 2051, 0);
      Integer integer2 = new Integer(509);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(integer1, (Integer) null, integer2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14281()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14829()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10194()  throws Throwable  {
    try {
      boolean[] booleanArray0 = new boolean[17];
      booleanArray0[0] = true;
      booleanArray0[14] = true;
      boolean boolean0 = BooleanUtils.xor(booleanArray0);
      String string0 = "otf";
      boolean boolean1 = BooleanUtils.toBoolean("otf");
      Integer integer0 = new Integer(115);
      Boolean boolean2 = BooleanUtils.toBooleanObject(";M URtO%qGU}t");
      boolean boolean3 = BooleanUtils.toBoolean(599);
      boolean boolean4 = BooleanUtils.toBoolean_original("false");
      Boolean boolean5 = BooleanUtils.toBooleanObject("false");
      boolean boolean6 = BooleanUtils.toBoolean_original("+K");
      Boolean boolean7 = new Boolean("false");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(599, 16, 3378);
    }

public void test7400()  throws Throwable  {
    try {
      boolean[] booleanArray0 = new boolean[2];
      booleanArray0[0] = true;
      booleanArray0[1] = true;
      boolean boolean0 = BooleanUtils.xor(booleanArray0);
      boolean boolean1 = BooleanUtils.toBoolean("otf");
      Integer integer0 = new Integer(115);
      Boolean boolean2 = BooleanUtils.toBooleanObject(";M URtO%qGU}t");
      boolean boolean3 = BooleanUtils.toBoolean(599);
      boolean boolean4 = BooleanUtils.toBoolean_original("false");
      Boolean boolean5 = BooleanUtils.toBooleanObject("false");
      boolean boolean6 = BooleanUtils.toBoolean_original("+K");
      Boolean boolean7 = new Boolean("false");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(599, 16, 3378);
    }

public void test10476()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25()  throws Throwable  {
    try {
      String string0 = null;
      boolean boolean0 = BooleanUtils.toBoolean((String) null);
      Boolean boolean1 = BooleanUtils.toBooleanObject(false);
      Boolean boolean2 = BooleanUtils.negate(boolean1);
      String string1 = BooleanUtils.toStringOnOff(false);
      Boolean boolean3 = BooleanUtils.toBooleanObject(false);
      Integer integer0 = new Integer(0);
      Integer integer1 = new Integer(1777);
      boolean boolean4 = BooleanUtils.toBoolean(integer0, integer0, integer1);
      Integer integer2 = new Integer(0);
      Integer integer3 = BooleanUtils.toIntegerObject(boolean3, integer0, integer2, integer2);
      int int0 = 68;
      int int1 = BooleanUtils.toInteger(false, (-1), 68);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(68, (-1), 3363);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12955()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10890()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2948()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringYesNo(true);
      Integer integer0 = new Integer(115);
      Integer integer1 = new Integer(115);
      Integer integer2 = new Integer(115);
      Boolean boolean0 = BooleanUtils.toBooleanObject(integer1, integer2, (Integer) null, integer2);
      boolean boolean1 = BooleanUtils.toBoolean((String) null);
      String string1 = BooleanUtils.toStringTrueFalse(boolean0);
      boolean boolean2 = BooleanUtils.toBoolean("--");
      boolean boolean3 = BooleanUtils.toBoolean_original("o<");
      boolean boolean4 = BooleanUtils.toBoolean((String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("--", "(sM7wcUG*85hu@$fm", "(sM7wcUG*85hu@$fm");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2415()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean(0);
      boolean boolean1 = BooleanUtils.toBoolean_original("!!d:N:5,mvyV%wm");
      boolean boolean2 = BooleanUtils.toBoolean_original("!!d:N:5,mvyV%wm");
      String string0 = BooleanUtils.toStringOnOff(false);
      Boolean boolean3 = BooleanUtils.toBooleanObject(0);
      boolean boolean4 = BooleanUtils.toBoolean("--");
      Boolean[] booleanArray0 = new Boolean[2];
      booleanArray0[0] = boolean3;
      booleanArray0[1] = boolean3;
      Boolean boolean5 = BooleanUtils.xor(booleanArray0);
      String string1 = BooleanUtils.toStringTrueFalse(boolean5);
      boolean boolean6 = BooleanUtils.toBoolean("!!d:N:5,mvyV%wm");
      boolean boolean7 = BooleanUtils.toBoolean_original("#E/+");
      boolean boolean8 = BooleanUtils.toBoolean("false");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("false", "The String did not match either specified value", "--");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2268()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean0 = BooleanUtils.toBoolean("-n");
      boolean boolean1 = BooleanUtils.toBoolean("#E/+");
      boolean boolean2 = BooleanUtils.toBoolean_original("true");
      boolean boolean3 = BooleanUtils.toBoolean("true");
      Integer integer0 = new Integer(3118);
      Boolean boolean4 = new Boolean("-n");
      String string1 = BooleanUtils.toStringOnOff(boolean4);
      Integer integer1 = BooleanUtils.toIntegerObject(false);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("sEv+W*TJ3q!%1Z6A", "#E/+", "true");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2190()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("on");
      String string0 = BooleanUtils.toStringTrueFalse(false);
      String string1 = BooleanUtils.toStringOnOff(true);
      Boolean boolean1 = BooleanUtils.toBooleanObject((-2033));
      Integer integer0 = BooleanUtils.toIntegerObject(true);
      Integer integer1 = BooleanUtils.toIntegerObject(true);
      Boolean boolean2 = null;
      boolean boolean3 = BooleanUtils.isTrue((Boolean) null);
      boolean boolean4 = BooleanUtils.toBoolean_original("on");
      Boolean boolean5 = BooleanUtils.toBooleanObject("on");
      int int0 = 1;
      int int1 = (-2713);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(1, (-2713), (-2713));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1178()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringTrueFalse(true);
      Integer integer0 = null;
      Integer integer1 = new Integer(115);
      Boolean boolean0 = BooleanUtils.toBooleanObject((Integer) null, (Integer) null, (Integer) null, integer1);
      String string1 = "--";
      boolean boolean1 = BooleanUtils.toBoolean("--");
      String string2 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean2 = BooleanUtils.toBoolean("#E/+");
      boolean boolean3 = BooleanUtils.toBoolean_original("true");
      boolean boolean4 = BooleanUtils.toBoolean("true");
      String string3 = "3";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean((String) null, "The String did not match either specified value", "T|TJc<#iH$_E@");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test828()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean(0);
      String string0 = "!!d:N:5,mvyV%wm";
      boolean boolean1 = BooleanUtils.toBoolean_original("!!d:N:5,mvyV%wm");
      String string1 = BooleanUtils.toStringTrueFalse(false);
      boolean boolean2 = BooleanUtils.toBoolean_original("!!d:N:5,mvyV%wm");
      String string2 = BooleanUtils.toStringOnOff(false);
      Boolean boolean3 = BooleanUtils.toBooleanObject(0);
      Integer integer0 = BooleanUtils.toIntegerObject(false);
      Integer integer1 = BooleanUtils.toIntegerObject(true);
      boolean boolean4 = BooleanUtils.isTrue((Boolean) null);
      boolean boolean5 = BooleanUtils.toBoolean_original("off");
      Boolean boolean6 = BooleanUtils.toBooleanObject("false");
      boolean boolean7 = BooleanUtils.toBoolean(0, (-453), 0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean((-453), 0, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test752()  throws Throwable  {
    try {
      int int0 = BooleanUtils.toInteger(true, 0, (-1357));
      Boolean boolean0 = BooleanUtils.toBooleanObject(true);
      boolean boolean1 = BooleanUtils.isFalse(boolean0);
      Boolean boolean2 = Boolean.TRUE;
      Integer integer0 = BooleanUtils.toIntegerObject(boolean2);
      String string0 = BooleanUtils.toStringYesNo(true);
      String string1 = BooleanUtils.toStringYesNo(boolean2);
      Boolean boolean3 = BooleanUtils.toBooleanObject((String) null);
      Integer integer1 = new Integer((-1357));
      Boolean boolean4 = BooleanUtils.toBooleanObject(integer0, integer0, integer1, integer1);
      Boolean boolean5 = Boolean.valueOf(false);
      boolean boolean6 = BooleanUtils.toBooleanDefaultIfNull(boolean5, true);
      boolean boolean7 = BooleanUtils.toBoolean((String) null);
      boolean boolean8 = BooleanUtils.toBoolean_original("yes");
      boolean boolean9 = BooleanUtils.toBoolean("yes");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("3", (String) null, (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test534()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toString(true, (String) null, (String) null);
      Integer integer0 = new Integer(115);
      Boolean boolean0 = BooleanUtils.toBooleanObject((Integer) null, (Integer) null, (Integer) null, integer0);
      boolean boolean1 = BooleanUtils.toBoolean("--");
      String string1 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean2 = BooleanUtils.isTrue((Boolean) null);
      boolean boolean3 = BooleanUtils.toBoolean_original("--");
      Boolean boolean4 = BooleanUtils.toBooleanObject("^-(v%");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(1007, (-1073741822), 3879);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test53()  throws Throwable  {
    try {
      int int0 = 0;
      int int1 = BooleanUtils.toInteger(true, 0, (-1357));
      Boolean boolean0 = BooleanUtils.toBooleanObject(true);
      boolean boolean1 = BooleanUtils.isFalse(boolean0);
      Boolean boolean2 = Boolean.TRUE;
      Integer integer0 = BooleanUtils.toIntegerObject(boolean2);
      String string0 = BooleanUtils.toStringYesNo(true);
      String string1 = BooleanUtils.toStringYesNo(boolean2);
      Boolean boolean3 = BooleanUtils.toBooleanObject((String) null);
      Integer integer1 = new Integer((-1357));
      Boolean boolean4 = BooleanUtils.toBooleanObject(integer0, integer0, integer1, integer1);
      Boolean boolean5 = Boolean.valueOf(false);
      boolean boolean6 = BooleanUtils.toBooleanDefaultIfNull(boolean5, true);
      boolean boolean7 = BooleanUtils.toBoolean((String) null);
      boolean boolean8 = BooleanUtils.toBoolean_original((String) null);
      boolean boolean9 = BooleanUtils.toBoolean((String) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("3", (String) null, (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16074()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1397()  throws Throwable  {
    try {
      int int0 = BooleanUtils.toInteger(false, 0, 0);
      String string0 = "yes";
      boolean boolean0 = BooleanUtils.toBoolean_original("yes");
      Boolean boolean1 = Boolean.valueOf(false);
      Boolean boolean2 = BooleanUtils.negate(boolean1);
      String string1 = BooleanUtils.toStringYesNo(boolean2);
      int int1 = BooleanUtils.toInteger(true);
      Boolean boolean3 = BooleanUtils.toBooleanObject("g6ZV+NRr;F^|I [w8");
      boolean boolean4 = BooleanUtils.isNotFalse((Boolean) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(76, 0, 0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15230()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14674()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14326()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test523()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean(0, 0, (-1363));
      boolean boolean1 = BooleanUtils.toBoolean_original("|");
      Boolean[] booleanArray0 = new Boolean[1];
      Boolean boolean2 = new Boolean("{}");
      booleanArray0[0] = boolean2;
      Boolean boolean3 = BooleanUtils.xor(booleanArray0);
      boolean boolean4 = BooleanUtils.isNotFalse(boolean3);
      Boolean boolean5 = new Boolean(true);
      Integer integer0 = BooleanUtils.toIntegerObject(boolean5);
      boolean boolean6 = BooleanUtils.toBoolean_original((String) null);
      boolean[] booleanArray1 = new boolean[3];
      booleanArray1[0] = (boolean) boolean2;
      booleanArray1[1] = false;
      booleanArray1[2] = false;
      boolean boolean7 = BooleanUtils.xor(booleanArray1);
      Boolean boolean8 = BooleanUtils.xor(booleanArray0);
      int int0 = BooleanUtils.toInteger(false, 0, (-1840700267));
      Boolean boolean9 = BooleanUtils.toBooleanObject(0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean((-1363), 5, (-255));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test83()  throws Throwable  {
    try {
      Boolean boolean0 = Boolean.valueOf(false);
      String string0 = BooleanUtils.toStringOnOff(boolean0);
      boolean boolean1 = BooleanUtils.isNotTrue(boolean0);
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean boolean2 = BooleanUtils.toBoolean((-2599), (-2599), (-2599));
      boolean[] booleanArray0 = new boolean[5];
      booleanArray0[0] = false;
      booleanArray0[1] = true;
      booleanArray0[2] = false;
      booleanArray0[3] = true;
      booleanArray0[4] = false;
      boolean boolean3 = BooleanUtils.xor(booleanArray0);
      Integer integer0 = BooleanUtils.toIntegerObject(true);
      boolean boolean4 = BooleanUtils.toBoolean("off");
      int int0 = BooleanUtils.toInteger(true);
      Integer integer1 = new Integer(0);
      Boolean boolean5 = BooleanUtils.toBooleanObject(integer0, integer1, integer0, integer1);
      Integer integer2 = BooleanUtils.toIntegerObject(boolean5);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean((-1027), (-382), 43);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13440()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("ou");
      boolean boolean1 = BooleanUtils.toBoolean("Qv*F");
      Boolean boolean2 = BooleanUtils.toBooleanObject(110);
      Boolean boolean3 = BooleanUtils.toBooleanObject(2187);
      Integer integer0 = Integer.getInteger("deects4j.instrumentatioj.enabled", 120);
      Boolean[] booleanArray0 = new Boolean[3];
      booleanArray0[0] = boolean3;
      booleanArray0[1] = boolean3;
      booleanArray0[2] = boolean3;
      Boolean boolean4 = BooleanUtils.xor(booleanArray0);
      Integer integer1 = BooleanUtils.toIntegerObject(boolean4, integer0, integer0, integer0);
      boolean boolean5 = BooleanUtils.toBoolean_original("Array is empty");
      boolean boolean6 = BooleanUtils.toBoolean_original("zz$");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("%GCI", "Array is empty", "ift<*|tU");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12966()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12146()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8991()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15465()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6477()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("b-");
      boolean boolean1 = BooleanUtils.toBoolean_original("A blank string is not a valid number");
      int int0 = 362;
      boolean boolean2 = BooleanUtils.toBoolean("z)K<");
      Boolean boolean3 = BooleanUtils.toBooleanObject(false);
      boolean boolean4 = BooleanUtils.toBooleanDefaultIfNull(boolean3, true);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("b-", ", Length: ", "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4276()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean((String) null);
      Integer integer0 = BooleanUtils.toIntegerObject(false);
      Boolean boolean1 = BooleanUtils.toBooleanObject(integer0);
      boolean boolean2 = BooleanUtils.toBoolean_original("*N");
      int int0 = BooleanUtils.toInteger(false);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("~({5G&CbtNoY", "CO", (String) null, "off");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test3022()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringYesNo(true);
      Boolean boolean0 = BooleanUtils.toBooleanObject(108);
      String string1 = BooleanUtils.toStringYesNo(true);
      boolean boolean1 = BooleanUtils.toBoolean_original("yes");
      Integer integer0 = BooleanUtils.toIntegerObject(boolean0);
      Boolean boolean2 = BooleanUtils.negate(boolean0);
      Boolean boolean3 = BooleanUtils.toBooleanObject(true);
      String string2 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean4 = BooleanUtils.toBoolean("true");
      Boolean boolean5 = Boolean.valueOf("true");
      Boolean boolean6 = Boolean.valueOf("");
      String string3 = BooleanUtils.toStringYesNo(true);
      Integer integer1 = new Integer((-549));
      Integer integer2 = Integer.valueOf((-549));
      Boolean boolean7 = new Boolean("dkC|*GG</");
      boolean boolean8 = BooleanUtils.isTrue(boolean7);
      Integer integer3 = new Integer(108);
      Integer integer4 = new Integer(129);
      Integer integer5 = new Integer(4);
      Integer integer6 = new Integer((-2022213409));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(integer5, integer1, integer6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test578()  throws Throwable  {
    try {
      Boolean boolean0 = new Boolean("u5UoRRzp[K]:Q?*4|3");
      Integer integer0 = BooleanUtils.toIntegerObject(boolean0);
      String string0 = BooleanUtils.toStringTrueFalse(false);
      Integer integer1 = BooleanUtils.toIntegerObject(false);
      Boolean boolean1 = BooleanUtils.toBooleanObject((-744));
      String string1 = BooleanUtils.toStringOnOff(boolean1);
      boolean boolean2 = BooleanUtils.toBoolean("on");
      Boolean boolean3 = Boolean.valueOf("The String did not match any specified value");
      Boolean boolean4 = Boolean.valueOf("on");
      String string2 = BooleanUtils.toStringTrueFalse(boolean4);
      String string3 = BooleanUtils.toStringYesNo(false);
      Integer integer2 = new Integer((-1254));
      Integer integer3 = new Integer((-1254));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(integer0, integer3, integer3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test339()  throws Throwable  {
    try {
      int int0 = (-1);
      Integer integer0 = new Integer((-1));
      Boolean boolean0 = BooleanUtils.toBooleanObject(integer0);
      boolean boolean1 = BooleanUtils.toBoolean("-0x");
      boolean boolean2 = BooleanUtils.toBoolean_original("-0x");
      Integer integer1 = new Integer(362);
      Integer integer2 = new Integer(0);
      Integer integer3 = new Integer((-1));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match any specified value
      BooleanUtils.toBooleanObject(integer1, integer2, integer2, integer3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test15()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean(1098, (-1912), 1098);
      Boolean boolean1 = BooleanUtils.toBooleanObject("B*`GL)d,RIQ/?@");
      boolean boolean2 = BooleanUtils.isFalse((Boolean) null);
      boolean boolean3 = BooleanUtils.toBoolean((String) null);
      Boolean boolean4 = BooleanUtils.toBooleanObject((String) null);
      Boolean[] booleanArray0 = new Boolean[8];
      booleanArray0[0] = null;
      booleanArray0[1] = null;
      Integer integer0 = new Integer((-2626));
      Boolean boolean5 = BooleanUtils.toBooleanObject(integer0, integer0, (Integer) null, integer0);
      booleanArray0[2] = boolean5;
      Boolean boolean6 = BooleanUtils.toBooleanObject((String) null, (String) null, "", (String) null);
      booleanArray0[3] = boolean6;
      booleanArray0[4] = null;
      Boolean boolean7 = BooleanUtils.toBooleanObject("B*`GL)d,RIQ/?@", "", "B*`GL)d,RIQ/?@", "");
      booleanArray0[5] = boolean7;
      booleanArray0[6] = null;
      booleanArray0[7] = null;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The array must not contain any null elements
      BooleanUtils.xor(booleanArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test9()  throws Throwable  {
    try {
      Integer integer0 = new Integer(0);
      Boolean boolean0 = BooleanUtils.toBooleanObject(integer0);
      boolean boolean1 = BooleanUtils.toBoolean("-0x");
      String string0 = "<";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("-0x", "<", "<");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test5()  throws Throwable  {
    try {
      int int0 = (-947);
      Integer integer0 = new Integer((-947));
      Boolean boolean0 = BooleanUtils.toBooleanObject(integer0, integer0, integer0, integer0);
      boolean boolean1 = BooleanUtils.toBoolean_original("");
      Integer integer1 = BooleanUtils.toIntegerObject(false);
      String string0 = "a";
      String string1 = BooleanUtils.toString(false, "a", "");
      boolean boolean2 = true;
      String string2 = BooleanUtils.toStringTrueFalse(true);
      int int1 = 0;
      Boolean boolean3 = BooleanUtils.toBooleanObject(0, 2140, 0, 0);
      Integer integer2 = BooleanUtils.toIntegerObject(boolean3);
      String string3 = BooleanUtils.toString(boolean0, "", "no", "true");
      Integer integer3 = BooleanUtils.toIntegerObject(true);
      String string4 = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("UG", (String) null, (String) null, "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test3022()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringYesNo(true);
      Boolean boolean0 = BooleanUtils.toBooleanObject(108);
      String string1 = BooleanUtils.toStringYesNo(true);
      boolean boolean1 = BooleanUtils.toBoolean_original("yes");
      Integer integer0 = BooleanUtils.toIntegerObject(boolean0);
      Boolean boolean2 = BooleanUtils.negate(boolean0);
      Boolean boolean3 = BooleanUtils.toBooleanObject(true);
      String string2 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean4 = BooleanUtils.toBoolean("true");
      Boolean boolean5 = Boolean.valueOf("true");
      Boolean boolean6 = Boolean.valueOf("");
      String string3 = BooleanUtils.toStringYesNo(true);
      Integer integer1 = new Integer((-549));
      Integer integer2 = Integer.valueOf((-549));
      Boolean boolean7 = new Boolean("dkC|*GG</");
      boolean boolean8 = BooleanUtils.isTrue(boolean7);
      Integer integer3 = new Integer(108);
      Integer integer4 = new Integer(129);
      Integer integer5 = new Integer(4);
      Integer integer6 = new Integer((-2022213409));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(integer5, integer1, integer6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test578()  throws Throwable  {
    try {
      Boolean boolean0 = new Boolean("u5UoRRzp[K]:Q?*4|3");
      Integer integer0 = BooleanUtils.toIntegerObject(boolean0);
      String string0 = BooleanUtils.toStringTrueFalse(false);
      Integer integer1 = BooleanUtils.toIntegerObject(false);
      Boolean boolean1 = BooleanUtils.toBooleanObject((-744));
      String string1 = BooleanUtils.toStringOnOff(boolean1);
      boolean boolean2 = BooleanUtils.toBoolean("on");
      Boolean boolean3 = Boolean.valueOf("The String did not match any specified value");
      Boolean boolean4 = Boolean.valueOf("on");
      String string2 = BooleanUtils.toStringTrueFalse(boolean4);
      String string3 = BooleanUtils.toStringYesNo(false);
      Integer integer2 = new Integer((-1254));
      Integer integer3 = new Integer((-1254));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(integer0, integer3, integer3);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9_dup1()  throws Throwable  {
    try {
      Integer integer0 = new Integer(0);
      Boolean boolean0 = BooleanUtils.toBooleanObject(integer0);
      boolean boolean1 = BooleanUtils.toBoolean("-0x");
      String string0 = "<";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("-0x", "<", "<");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12036()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1212()  throws Throwable  {
    try {
      int int0 = (-1319);
      boolean boolean0 = BooleanUtils.toBoolean((-1319));
      String string0 = BooleanUtils.toStringOnOff(true);
      boolean boolean1 = BooleanUtils.toBoolean_original("Ds}");
      boolean boolean2 = BooleanUtils.toBoolean_original("on");
      boolean boolean3 = BooleanUtils.toBoolean(97);
      Boolean boolean4 = BooleanUtils.toBooleanObject(97);
      boolean boolean5 = BooleanUtils.isNotFalse(boolean4);
      String string1 = "cMYM.7XSk^";
      String string2 = "8k0wm72`>#";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("HW7yTQsZXGPbvy>K", "Ds}

public void test14159()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test344()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringYesNo(true);
      Boolean boolean0 = BooleanUtils.toBooleanObject(false);
      String string1 = BooleanUtils.toStringOnOff(boolean0);
      boolean boolean1 = BooleanUtils.isTrue(boolean0);
      boolean boolean2 = BooleanUtils.toBoolean(65, 65, 65);
      int int0 = BooleanUtils.toInteger(false);
      Boolean boolean3 = BooleanUtils.toBooleanObject((-769), 0, 0, (-769));
      Integer integer0 = BooleanUtils.toIntegerObject((Boolean) null);
      boolean boolean4 = BooleanUtils.toBoolean_original("yes");
      Integer integer1 = BooleanUtils.toIntegerObject(false);
      Boolean boolean5 = BooleanUtils.toBooleanObject("true");
      Integer integer2 = new Integer(0);
      Integer integer3 = new Integer((-1316));
      Integer integer4 = new Integer(108);
      Boolean boolean6 = BooleanUtils.toBooleanObject(integer3, integer3, integer4, integer4);
      Boolean boolean7 = Boolean.TRUE;
      Integer integer5 = BooleanUtils.toIntegerObject(boolean7);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(0, 108, (-1316));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test47()  throws Throwable  {
    try {
      Integer integer0 = new Integer(675);
      Integer integer1 = BooleanUtils.toIntegerObject((Boolean) null, integer0, integer0, integer0);
      int int0 = BooleanUtils.toInteger((Boolean) null, 3280, (-1992), (-1992));
      boolean boolean0 = BooleanUtils.isNotTrue((Boolean) null);
      Boolean boolean1 = BooleanUtils.toBooleanObject(675);
      boolean boolean2 = BooleanUtils.toBoolean((String) null);
      Boolean boolean3 = BooleanUtils.toBooleanObject("false");
      boolean boolean4 = BooleanUtils.isFalse(boolean3);
      Integer integer2 = new Integer((-183));
      Integer integer3 = new Integer(120);
      Boolean boolean5 = BooleanUtils.toBooleanObject(integer0, integer0, integer2, integer3);
      boolean boolean6 = BooleanUtils.toBoolean_original("O");
      Boolean boolean7 = Boolean.FALSE;
      boolean boolean8 = BooleanUtils.isNotTrue(boolean7);
      boolean boolean9 = BooleanUtils.isFalse(boolean3);
      boolean boolean10 = BooleanUtils.toBoolean_original("The Array must not be null");
      String string0 = BooleanUtils.toStringTrueFalse(boolean1);
      String string1 = BooleanUtils.toStringOnOff((Boolean) null);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(68, 3254, 2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13730()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4983()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("amM[w!DyTvemB/eI%", "amM[w!DyTvemB/eI%", "amM[w!DyTvemB/eI%");
      String string0 = BooleanUtils.toStringTrueFalse(true);
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean boolean1 = BooleanUtils.toBoolean("t`pm");
      boolean boolean2 = BooleanUtils.toBoolean_original("true");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("true", "', is neither of type Map.Entry nor an Array", "3rray Selement ");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3301()  throws Throwable  {
    try {
      Integer integer0 = new Integer(1485);
      Integer integer1 = new Integer((-1));
      Integer integer2 = new Integer(1485);
      Boolean boolean0 = BooleanUtils.toBooleanObject(integer0, integer1, integer1, integer2);
      String string0 = BooleanUtils.toStringOnOff((Boolean) null);
      String string1 = BooleanUtils.toStringOnOff((Boolean) null);
      Integer integer3 = BooleanUtils.toIntegerObject(true);
      boolean boolean1 = BooleanUtils.toBoolean("&ea");
      Integer integer4 = Integer.valueOf(0);
      Integer integer5 = new Integer(0);
      Boolean boolean2 = BooleanUtils.toBooleanObject(integer4, integer5, integer3, integer0);
      boolean boolean3 = BooleanUtils.toBoolean("fn");
      String string2 = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean((String) null, ", '", "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2889()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("amM[w!DyTvemB/eIb%");
      Boolean boolean1 = BooleanUtils.toBooleanObject((-2179));
      boolean boolean2 = BooleanUtils.toBoolean(boolean1);
      String string0 = BooleanUtils.toStringTrueFalse(true);
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean boolean3 = BooleanUtils.toBoolean("t`pm");
      String string1 = "true";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("amM[w!DyTvemB/eIb%", "true", "true");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2012()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("[P");
      Integer integer0 = BooleanUtils.toIntegerObject(true);
      String string0 = BooleanUtils.toStringTrueFalse(false);
      BooleanUtils booleanUtils0 = new BooleanUtils();
      Boolean boolean1 = BooleanUtils.toBooleanObject((-1894), (-1894), 1872, (-1894));
      boolean boolean2 = BooleanUtils.toBoolean("on");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("/2{:r3", ",`LD.", ",`LD.");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1889()  throws Throwable  {
    try {
      Integer integer0 = BooleanUtils.toIntegerObject(false);
      Integer integer1 = Integer.valueOf(84);
      boolean boolean0 = BooleanUtils.toBoolean(integer0, integer0, integer1);
      String string0 = "-0x";
      Boolean boolean1 = BooleanUtils.toBooleanObject("-0x");
      boolean boolean2 = BooleanUtils.toBoolean((Boolean) null);
      boolean boolean3 = BooleanUtils.toBoolean_original("-0x");
      Integer integer2 = BooleanUtils.toIntegerObject((Boolean) null);
      Integer integer3 = new Integer(84);
      Integer integer4 = new Integer(38);
      Boolean boolean4 = BooleanUtils.toBooleanObject((Integer) null, (Integer) null, integer3, integer4);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(38, 84, 114);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test127()  throws Throwable  {
    try {
      int int0 = (-2402);
      Boolean boolean0 = BooleanUtils.toBooleanObject((-2402), (-2402), 0, (-2402));
      Integer integer0 = BooleanUtils.toIntegerObject((Boolean) null);
      Integer integer1 = new Integer(0);
      Integer integer2 = BooleanUtils.toIntegerObject(false, (Integer) null, integer1);
      Boolean boolean1 = BooleanUtils.toBooleanObject(false);
      boolean boolean2 = BooleanUtils.isFalse(boolean1);
      Integer integer3 = new Integer(0);
      Integer integer4 = BooleanUtils.toIntegerObject(true, (Integer) null, integer3);
      String string0 = BooleanUtils.toStringYesNo(false);
      boolean boolean3 = BooleanUtils.toBoolean((Boolean) null);
      String string1 = BooleanUtils.toStringTrueFalse(false);
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean boolean4 = BooleanUtils.toBoolean("no");
      String string2 = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("", "C&lcI", "The array must not contain any null elements");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test63()  throws Throwable  {
    try {
      int int0 = 1485;
      Integer integer0 = new Integer(1485);
      Integer integer1 = new Integer((-1));
      Integer integer2 = new Integer(1485);
      Boolean boolean0 = BooleanUtils.toBooleanObject(integer0, integer1, integer1, integer2);
      String string0 = BooleanUtils.toStringTrueFalse((Boolean) null);
      String string1 = BooleanUtils.toString(true, (String) null, "X:DTpyq|r3T");
      String string2 = BooleanUtils.toStringOnOff((Boolean) null);
      Integer integer3 = BooleanUtils.toIntegerObject(true);
      boolean boolean1 = BooleanUtils.toBoolean("&ea");
      BooleanUtils booleanUtils0 = new BooleanUtils();
      Integer integer4 = Integer.valueOf(0);
      Integer integer5 = new Integer(0);
      Boolean boolean2 = BooleanUtils.toBooleanObject(integer4, integer5, integer3, integer0);
      boolean boolean3 = BooleanUtils.toBoolean("SfvA");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean((String) null, ", '", "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test13()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("]\"-tE:Y");
      int int0 = 0;
      boolean boolean1 = BooleanUtils.toBoolean(0);
      int int1 = (-1046);
      Integer integer0 = new Integer((-1046));
      String string0 = "false";
      Integer integer1 = Integer.getInteger("false");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(integer0, (Integer) null, (Integer) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test1889()  throws Throwable  {
    try {
      Integer integer0 = BooleanUtils.toIntegerObject(false);
      Integer integer1 = Integer.valueOf(84);
      boolean boolean0 = BooleanUtils.toBoolean(integer0, integer0, integer1);
      String string0 = "-0x";
      Boolean boolean1 = BooleanUtils.toBooleanObject("-0x");
      boolean boolean2 = BooleanUtils.toBoolean((Boolean) null);
      boolean boolean3 = BooleanUtils.toBoolean_original("-0x");
      Integer integer2 = BooleanUtils.toIntegerObject((Boolean) null);
      Integer integer3 = new Integer(84);
      Integer integer4 = new Integer(38);
      Boolean boolean4 = BooleanUtils.toBooleanObject((Integer) null, (Integer) null, integer3, integer4);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(38, 84, 114);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test127()  throws Throwable  {
    try {
      int int0 = (-2402);
      Boolean boolean0 = BooleanUtils.toBooleanObject((-2402), (-2402), 0, (-2402));
      Integer integer0 = BooleanUtils.toIntegerObject((Boolean) null);
      Integer integer1 = new Integer(0);
      Integer integer2 = BooleanUtils.toIntegerObject(false, (Integer) null, integer1);
      Boolean boolean1 = BooleanUtils.toBooleanObject(false);
      boolean boolean2 = BooleanUtils.isFalse(boolean1);
      Integer integer3 = new Integer(0);
      Integer integer4 = BooleanUtils.toIntegerObject(true, (Integer) null, integer3);
      String string0 = BooleanUtils.toStringYesNo(false);
      boolean boolean3 = BooleanUtils.toBoolean((Boolean) null);
      String string1 = BooleanUtils.toStringTrueFalse(false);
      BooleanUtils booleanUtils0 = new BooleanUtils();
      boolean boolean4 = BooleanUtils.toBoolean("no");
      String string2 = "";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("", "C&lcI", "The array must not contain any null elements");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test63()  throws Throwable  {
    try {
      int int0 = 1485;
      Integer integer0 = new Integer(1485);
      Integer integer1 = new Integer((-1));
      Integer integer2 = new Integer(1485);
      Boolean boolean0 = BooleanUtils.toBooleanObject(integer0, integer1, integer1, integer2);
      String string0 = BooleanUtils.toStringTrueFalse((Boolean) null);
      String string1 = BooleanUtils.toString(true, (String) null, "X:DTpyq|r3T");
      String string2 = BooleanUtils.toStringOnOff((Boolean) null);
      Integer integer3 = BooleanUtils.toIntegerObject(true);
      boolean boolean1 = BooleanUtils.toBoolean("&ea");
      BooleanUtils booleanUtils0 = new BooleanUtils();
      Integer integer4 = Integer.valueOf(0);
      Integer integer5 = new Integer(0);
      Boolean boolean2 = BooleanUtils.toBooleanObject(integer4, integer5, integer3, integer0);
      boolean boolean3 = BooleanUtils.toBoolean("SfvA");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean((String) null, ", '", "");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13_dup1()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean_original("]\"-tE:Y");
      int int0 = 0;
      boolean boolean1 = BooleanUtils.toBoolean(0);
      int int1 = (-1046);
      Integer integer0 = new Integer((-1046));
      String string0 = "false";
      Integer integer1 = Integer.getInteger("false");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(integer0, (Integer) null, (Integer) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15446()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11224()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2849()  throws Throwable  {
    try {
      Boolean boolean0 = BooleanUtils.toBooleanObject(121);
      String string0 = BooleanUtils.toStringOnOff(false);
      Integer integer0 = BooleanUtils.toIntegerObject(false);
      Integer integer1 = new Integer(69);
      boolean boolean1 = BooleanUtils.toBoolean(integer0, integer0, integer1);
      Boolean boolean2 = BooleanUtils.toBooleanObject(83);
      boolean boolean3 = BooleanUtils.toBoolean(boolean2);
      Boolean boolean4 = Boolean.FALSE;
      boolean boolean5 = BooleanUtils.isNotTrue(boolean4);
      boolean boolean6 = BooleanUtils.toBoolean_original("off");
      String string1 = BooleanUtils.toStringOnOff(false);
      int int0 = 45;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(69, 45, 83);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test31()  throws Throwable  {
    try {
      Boolean[] booleanArray0 = new Boolean[1];
      Boolean boolean0 = BooleanUtils.toBooleanObject(true);
      booleanArray0[0] = boolean0;
      Boolean boolean1 = BooleanUtils.xor(booleanArray0);
      boolean boolean2 = BooleanUtils.isNotTrue(boolean1);
      Integer integer0 = new Integer(1336);
      Integer integer1 = BooleanUtils.toIntegerObject(true, integer0, (Integer) null);
      String string0 = BooleanUtils.toStringTrueFalse(true);
      String string1 = BooleanUtils.toStringOnOff(true);
      boolean boolean3 = BooleanUtils.toBoolean("true");
      Integer integer2 = new Integer(43);
      Integer integer3 = BooleanUtils.toIntegerObject(true, (Integer) null, integer2);
      Boolean boolean4 = BooleanUtils.toBooleanObject("on", "on", "true", "true");
      String string2 = BooleanUtils.toStringOnOff(boolean0);
      Integer integer4 = BooleanUtils.toIntegerObject(false);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(0, (-2165), (-296));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15()  throws Throwable  {
    try {
      Boolean boolean0 = Boolean.FALSE;
      String string0 = BooleanUtils.toStringOnOff(boolean0);
      boolean boolean1 = BooleanUtils.toBoolean("off");
      boolean boolean2 = BooleanUtils.isNotFalse(boolean0);
      String string1 = "2J)wSe[jcI";
      Boolean boolean3 = BooleanUtils.toBooleanObject("2J)wSe[jcI");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("off", "The Integer did not match either specified value", "2J)wSe[jcI");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12256()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4214()  throws Throwable  {
    try {
      Boolean boolean0 = BooleanUtils.toBooleanObject(900);
      boolean boolean1 = BooleanUtils.isFalse(boolean0);
      String string0 = "true";
      boolean boolean2 = BooleanUtils.toBoolean("true");
      Integer integer0 = new Integer(900);
      Boolean boolean3 = BooleanUtils.toBooleanObject(integer0);
      boolean boolean4 = BooleanUtils.toBoolean_original("true");
      Integer integer1 = new Integer(900);
      int int0 = 101;
      Integer integer2 = new Integer(101);
      int int1 = (-1);
      Integer integer3 = new Integer((-1));
      Integer integer4 = new Integer(900);
      Integer integer5 = new Integer(759);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(integer3, integer4, integer5);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test16852()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("O7");
      Boolean boolean1 = Boolean.valueOf(">ry+*?h@yZUo5v");
      boolean boolean2 = BooleanUtils.isNotTrue(boolean1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("O7", "/q}C**", "%0Bb,Uc@5I5*=-JMB=");
    }

public void test15713()  throws Throwable  {
    try {
      Boolean boolean0 = BooleanUtils.toBooleanObject(false);
      boolean boolean1 = BooleanUtils.toBoolean("I!");
      String string0 = "U;L%";
      boolean boolean2 = BooleanUtils.toBoolean("U;L%");
      boolean boolean3 = BooleanUtils.toBooleanDefaultIfNull(boolean0, false);
      boolean boolean4 = BooleanUtils.toBoolean("[lh");
      boolean boolean5 = BooleanUtils.toBoolean("[lh");
      String string1 = BooleanUtils.toStringTrueFalse(boolean0);
      Integer integer0 = new Integer(84);
      Integer integer1 = new Integer(57);
      Integer integer2 = new Integer(57);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(integer0, integer1, integer2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3019()  throws Throwable  {
    try {
      Boolean boolean0 = Boolean.FALSE;
      String string0 = BooleanUtils.toStringOnOff(boolean0);
      boolean boolean1 = BooleanUtils.toBoolean("off");
      BooleanUtils booleanUtils0 = new BooleanUtils();
      Integer integer0 = new Integer((-100));
      Integer integer1 = new Integer((-100));
      Integer integer2 = new Integer(79);
      Boolean boolean2 = BooleanUtils.toBooleanObject(integer0, integer1, integer0, integer2);
      Boolean boolean3 = new Boolean("off");
      Boolean boolean4 = new Boolean(false);
      String string1 = ":";
      String string2 = "G/0;QN";
      boolean boolean5 = BooleanUtils.toBoolean_original("%es");
      Boolean boolean6 = Boolean.TRUE;
      Boolean boolean7 = Boolean.FALSE;
      Boolean boolean8 = Boolean.TRUE;
      String string3 = BooleanUtils.toStringOnOff(boolean7);
      Boolean boolean9 = Boolean.FALSE;
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject(":", "off", "649x{AObvLA!ad{%<", "G/0;QN");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1775()  throws Throwable  {
    try {
      Boolean boolean0 = Boolean.valueOf(true);
      String string0 = BooleanUtils.toStringTrueFalse(true);
      boolean boolean1 = BooleanUtils.toBoolean_original("true");
      boolean boolean2 = BooleanUtils.isNotFalse(boolean0);
      boolean boolean3 = BooleanUtils.toBoolean((-2698), (-2698), (-2964));
      Boolean boolean4 = BooleanUtils.toBooleanObject(1);
      Integer integer0 = new Integer((-1609));
      Boolean boolean5 = BooleanUtils.toBooleanObject(integer0);
      String string1 = BooleanUtils.toStringYesNo(true);
      int int0 = new Integer((-1609));
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test947()  throws Throwable  {
    try {
      Boolean boolean0 = Boolean.valueOf(false);
      String string0 = BooleanUtils.toStringOnOff(boolean0);
      boolean boolean1 = BooleanUtils.toBoolean_original("off");
      boolean boolean2 = BooleanUtils.isNotFalse(boolean0);
      boolean boolean3 = BooleanUtils.toBoolean((-2698), (-2698), (-2964));
      Boolean boolean4 = BooleanUtils.toBooleanObject(1);
      Integer integer0 = new Integer((-1609));
      Boolean boolean5 = BooleanUtils.toBooleanObject(integer0);
      String string1 = BooleanUtils.toStringYesNo(false);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("}Zh5)QX 0h`", "", "', is neither of type Map.Entry nor an Array");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test679()  throws Throwable  {
    try {
      Boolean boolean0 = Boolean.valueOf(true);
      String string0 = BooleanUtils.toStringOnOff(boolean0);
      boolean boolean1 = BooleanUtils.toBoolean_original("on");
      boolean boolean2 = BooleanUtils.isNotFalse(boolean0);
      boolean boolean3 = BooleanUtils.toBoolean((-2698), (-2698), (-2964));
      Boolean boolean4 = BooleanUtils.toBooleanObject(1);
      int int0 = (-1609);
      Integer integer0 = new Integer((-1609));
      Boolean boolean5 = BooleanUtils.toBooleanObject(integer0);
      String string1 = BooleanUtils.toStringYesNo(true);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("}Zh5)QX 0h`", "", "', is neither of type Map.Entry nor an Array");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test947()  throws Throwable  {
    try {
      Boolean boolean0 = Boolean.valueOf(false);
      String string0 = BooleanUtils.toStringOnOff(boolean0);
      boolean boolean1 = BooleanUtils.toBoolean_original("off");
      boolean boolean2 = BooleanUtils.isNotFalse(boolean0);
      boolean boolean3 = BooleanUtils.toBoolean((-2698), (-2698), (-2964));
      Boolean boolean4 = BooleanUtils.toBooleanObject(1);
      Integer integer0 = new Integer((-1609));
      Boolean boolean5 = BooleanUtils.toBooleanObject(integer0);
      String string1 = BooleanUtils.toStringYesNo(false);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("}Zh5)QX 0h`", "", "', is neither of type Map.Entry nor an Array");
    }

public void test679()  throws Throwable  {
    try {
      Boolean boolean0 = Boolean.valueOf(true);
      String string0 = BooleanUtils.toStringOnOff(boolean0);
      boolean boolean1 = BooleanUtils.toBoolean_original("on");
      boolean boolean2 = BooleanUtils.isNotFalse(boolean0);
      boolean boolean3 = BooleanUtils.toBoolean((-2698), (-2698), (-2964));
      Boolean boolean4 = BooleanUtils.toBooleanObject(1);
      int int0 = (-1609);
      Integer integer0 = new Integer((-1609));
      Boolean boolean5 = BooleanUtils.toBooleanObject(integer0);
      String string1 = BooleanUtils.toStringYesNo(true);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("}Zh5)QX 0h`", "", "', is neither of type Map.Entry nor an Array");
    }

public void test11785()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringOnOff(true);
      boolean boolean0 = BooleanUtils.toBoolean_original("__");
      Boolean boolean1 = BooleanUtils.toBooleanObject((-1732));
      boolean boolean2 = BooleanUtils.toBoolean_original("Im");
      Integer integer0 = new Integer((-2706));
      Integer integer1 = new Integer(45);
      boolean boolean3 = BooleanUtils.toBoolean("on");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("Im", "__", "T(Rx[%8{lYT=");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test11370()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringOnOff(true);
      boolean boolean0 = BooleanUtils.toBoolean_original("__");
      Boolean boolean1 = BooleanUtils.toBooleanObject((-1732));
      boolean boolean2 = BooleanUtils.toBoolean_original("Im");
      Integer integer0 = new Integer((-2706));
      Integer integer1 = new Integer(45);
      boolean boolean3 = BooleanUtils.toBoolean("on");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("Im", "__", "T(RT[%R{lYT=");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test11807()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("[s]");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((Boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test11861()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1820()  throws Throwable  {
    try {
      Boolean boolean0 = new Boolean(false);
      String string0 = BooleanUtils.toStringOnOff(boolean0);
      Integer integer0 = new Integer((-1325));
      Integer integer1 = BooleanUtils.toIntegerObject(boolean0, integer0, integer0, integer0);
      Integer integer2 = new Integer((-1957));
      Integer integer3 = new Integer(101);
      Boolean boolean1 = BooleanUtils.toBooleanObject(integer2, integer1, integer3, integer2);
      String string1 = BooleanUtils.toStringYesNo((Boolean) null);
      String string2 = BooleanUtils.toStringOnOff(false);
      String string3 = BooleanUtils.toStringOnOff(false);
      boolean boolean2 = BooleanUtils.toBoolean("off");
      boolean boolean3 = BooleanUtils.toBoolean_original("off");
      Integer integer4 = new Integer(1861);
      Integer integer5 = new Integer(2556);
      Integer integer6 = new Integer((-1989));
      Integer integer7 = new Integer(101);
      Integer integer8 = new Integer(346);
      Integer integer9 = new Integer(346);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(integer7, integer8, integer9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1334()  throws Throwable  {
    try {
      int int0 = BooleanUtils.toInteger(false);
      boolean boolean0 = BooleanUtils.toBoolean_original("[s]b");
      Boolean boolean1 = BooleanUtils.toBooleanObject(false);
      boolean boolean2 = BooleanUtils.isNotFalse(boolean1);
      String string0 = BooleanUtils.toStringYesNo(true);
      Boolean boolean3 = BooleanUtils.toBooleanObject("yes", "[s]b", "yes", "");
      boolean boolean4 = BooleanUtils.isNotFalse(boolean1);
      boolean boolean5 = BooleanUtils.toBoolean_original("yes");
      int int1 = BooleanUtils.toInteger(true);
      Integer integer0 = new Integer(2892);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("[s]b", "__", "N?4>lo!]");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1071()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean(2192);
      Boolean boolean1 = BooleanUtils.toBooleanObject(")OEr\u0000<");
      String string0 = BooleanUtils.toStringOnOff((Boolean) null);
      boolean boolean2 = BooleanUtils.toBoolean_original((String) null);
      Boolean boolean3 = BooleanUtils.toBooleanObject(true);
      boolean boolean4 = BooleanUtils.isNotFalse((Boolean) null);
      String string1 = BooleanUtils.toStringYesNo(true);
      String string2 = "%but!";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("%but!", "yes", "c+\"+", (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test900()  throws Throwable  {
    try {
      Integer integer0 = new Integer((-201));
      Boolean boolean0 = BooleanUtils.toBooleanObject(integer0);
      boolean boolean1 = BooleanUtils.isTrue(boolean0);
      String string0 = BooleanUtils.toString(true, "", "");
      boolean boolean2 = BooleanUtils.toBoolean_original("gF`J;0!C}O_T*4Jg;");
      boolean boolean3 = BooleanUtils.toBoolean("", "", "");
      String string1 = BooleanUtils.toStringYesNo(boolean0);
      String string2 = BooleanUtils.toStringOnOff(true);
      String string3 = BooleanUtils.toStringOnOff(true);
      boolean boolean4 = BooleanUtils.toBoolean("on");
      boolean boolean5 = BooleanUtils.toBoolean_original("~0\"q2I=Ggtlb:");
      Integer integer1 = new Integer((-1935171849));
      Integer integer2 = new Integer(2377);
      Integer integer3 = new Integer(111);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(integer3, integer2, integer2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test145()  throws Throwable  {
    try {
      Boolean boolean0 = BooleanUtils.toBooleanObject("zIx$");
      Integer integer0 = new Integer(0);
      Integer integer1 = new Integer(0);
      Integer integer2 = new Integer(0);
      boolean boolean1 = BooleanUtils.toBoolean("zIx$");
      String string0 = BooleanUtils.toStringTrueFalse(false);
      Integer integer3 = BooleanUtils.toIntegerObject(false);
      int int0 = 1991;
      int int1 = 79;
      int int2 = BooleanUtils.toInteger((Boolean) null, 1991, 79, 1516);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("", "false", " V4D)!cP-OV", "K=4>WR<0X'$w?YcW-");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test71()  throws Throwable  {
    try {
      Boolean boolean0 = new Boolean(false);
      String string0 = BooleanUtils.toStringOnOff(boolean0);
      Integer integer0 = new Integer((-1325));
      Integer integer1 = BooleanUtils.toIntegerObject(boolean0, integer0, integer0, integer0);
      Integer integer2 = new Integer((-1957));
      Integer integer3 = new Integer(101);
      Boolean boolean1 = BooleanUtils.toBooleanObject(integer2, integer1, integer3, integer2);
      Boolean boolean2 = BooleanUtils.negate((Boolean) null);
      boolean boolean3 = BooleanUtils.isNotTrue((Boolean) null);
      String string1 = BooleanUtils.toStringTrueFalse(true);
      String string2 = BooleanUtils.toStringYesNo((Boolean) null);
      String string3 = BooleanUtils.toStringOnOff(false);
      String string4 = BooleanUtils.toStringOnOff(false);
      boolean boolean4 = BooleanUtils.toBoolean("true");
      boolean boolean5 = BooleanUtils.toBoolean_original("true");
      Integer integer4 = new Integer((-1957));
      Integer integer5 = new Integer((-1));
      Integer integer6 = new Integer(101);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(integer4, integer5, integer6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test9()  throws Throwable  {
    try {
      int int0 = BooleanUtils.toInteger(true);
      boolean boolean0 = BooleanUtils.toBoolean(1);
      String string0 = BooleanUtils.toStringOnOff(true);
      boolean boolean1 = BooleanUtils.toBoolean_original("");
      boolean boolean2 = BooleanUtils.toBoolean(1, 1, 1);
      String string1 = BooleanUtils.toStringTrueFalse(false);
      int int1 = (-2007);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match any specified value
      BooleanUtils.toBooleanObject(1, 0, (-2007), 69);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test11370()  throws Throwable  {
    try {
      String string0 = BooleanUtils.toStringOnOff(true);
      boolean boolean0 = BooleanUtils.toBoolean_original("__");
      Boolean boolean1 = BooleanUtils.toBooleanObject((-1732));
      boolean boolean2 = BooleanUtils.toBoolean_original("Im");
      Integer integer0 = new Integer((-2706));
      Integer integer1 = new Integer(45);
      boolean boolean3 = BooleanUtils.toBoolean("on");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("Im", "__", "T(RT[%R{lYT=");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test11807()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean("[s]");
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Array must not be null
      BooleanUtils.xor((Boolean[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test11861()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1820()  throws Throwable  {
    try {
      Boolean boolean0 = new Boolean(false);
      String string0 = BooleanUtils.toStringOnOff(boolean0);
      Integer integer0 = new Integer((-1325));
      Integer integer1 = BooleanUtils.toIntegerObject(boolean0, integer0, integer0, integer0);
      Integer integer2 = new Integer((-1957));
      Integer integer3 = new Integer(101);
      Boolean boolean1 = BooleanUtils.toBooleanObject(integer2, integer1, integer3, integer2);
      String string1 = BooleanUtils.toStringYesNo((Boolean) null);
      String string2 = BooleanUtils.toStringOnOff(false);
      String string3 = BooleanUtils.toStringOnOff(false);
      boolean boolean2 = BooleanUtils.toBoolean("off");
      boolean boolean3 = BooleanUtils.toBoolean_original("off");
      Integer integer4 = new Integer(1861);
      Integer integer5 = new Integer(2556);
      Integer integer6 = new Integer((-1989));
      Integer integer7 = new Integer(101);
      Integer integer8 = new Integer(346);
      Integer integer9 = new Integer(346);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(integer7, integer8, integer9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1334()  throws Throwable  {
    try {
      int int0 = BooleanUtils.toInteger(false);
      boolean boolean0 = BooleanUtils.toBoolean_original("[s]b");
      Boolean boolean1 = BooleanUtils.toBooleanObject(false);
      boolean boolean2 = BooleanUtils.isNotFalse(boolean1);
      String string0 = BooleanUtils.toStringYesNo(true);
      Boolean boolean3 = BooleanUtils.toBooleanObject("yes", "[s]b", "yes", "");
      boolean boolean4 = BooleanUtils.isNotFalse(boolean1);
      boolean boolean5 = BooleanUtils.toBoolean_original("yes");
      int int1 = BooleanUtils.toInteger(true);
      Integer integer0 = new Integer(2892);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("[s]b", "__", "N?4>lo!]");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test1071()  throws Throwable  {
    try {
      boolean boolean0 = BooleanUtils.toBoolean(2192);
      Boolean boolean1 = BooleanUtils.toBooleanObject(")OEr\u0000<");
      String string0 = BooleanUtils.toStringOnOff((Boolean) null);
      boolean boolean2 = BooleanUtils.toBoolean_original((String) null);
      Boolean boolean3 = BooleanUtils.toBooleanObject(true);
      boolean boolean4 = BooleanUtils.isNotFalse((Boolean) null);
      String string1 = BooleanUtils.toStringYesNo(true);
      String string2 = "%but!";
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match any specified value
      BooleanUtils.toBooleanObject("%but!", "yes", "c+\"+", (String) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test900()  throws Throwable  {
    try {
      Integer integer0 = new Integer((-201));
      Boolean boolean0 = BooleanUtils.toBooleanObject(integer0);
      boolean boolean1 = BooleanUtils.isTrue(boolean0);
      String string0 = BooleanUtils.toString(true, "", "");
      boolean boolean2 = BooleanUtils.toBoolean_original("gF`J;0!C}O_T*4Jg;");
      boolean boolean3 = BooleanUtils.toBoolean("", "", "");
      String string1 = BooleanUtils.toStringYesNo(boolean0);
      String string2 = BooleanUtils.toStringOnOff(true);
      String string3 = BooleanUtils.toStringOnOff(true);
      boolean boolean4 = BooleanUtils.toBoolean("on");
      boolean boolean5 = BooleanUtils.toBoolean_original("~0\"q2I=Ggtlb:");
      Integer integer1 = new Integer((-1935171849));
      Integer integer2 = new Integer(2377);
      Integer integer3 = new Integer(111);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(integer3, integer2, integer2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11861()  throws Throwable  {
    try {
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      BooleanUtils.toBoolean("Tru");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1820()  throws Throwable  {
    try {
      Boolean boolean0 = new Boolean(false);
      String string0 = BooleanUtils.toStringOnOff(boolean0);
      Integer integer0 = new Integer((-1325));
      Integer integer1 = BooleanUtils.toIntegerObject(boolean0, integer0, integer0, integer0);
      Integer integer2 = new Integer((-1957));
      Integer integer3 = new Integer(101);
      Boolean boolean1 = BooleanUtils.toBooleanObject(integer2, integer1, integer3, integer2);
      String string1 = BooleanUtils.toStringYesNo((Boolean) null);
      String string2 = BooleanUtils.toStringOnOff(false);
      String string3 = BooleanUtils.toStringOnOff(false);
      boolean boolean2 = BooleanUtils.toBoolean("off");
      boolean boolean3 = BooleanUtils.toBoolean_original("off");
      Integer integer4 = new Integer(1861);
      Integer integer5 = new Integer(2556);
      Integer integer6 = new Integer((-1989));
      Integer integer7 = new Integer(101);
      Integer integer8 = new Integer(346);
      Integer integer9 = new Integer(346);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The Integer did not match either specified value
      BooleanUtils.toBoolean(integer7, integer8, integer9);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1334()  throws Throwable  {
    try {
      int int0 = BooleanUtils.toInteger(false);
      boolean boolean0 = BooleanUtils.toBoolean_original("[s]b");
      Boolean boolean1 = BooleanUtils.toBooleanObject(false);
      boolean boolean2 = BooleanUtils.isNotFalse(boolean1);
      String string0 = BooleanUtils.toStringYesNo(true);
      Boolean boolean3 = BooleanUtils.toBooleanObject("yes", "[s]b", "yes", "");
      boolean boolean4 = BooleanUtils.isNotFalse(boolean1);
      boolean boolean5 = BooleanUtils.toBoolean_original("yes");
      int int1 = BooleanUtils.toInteger(true);
      Integer integer0 = new Integer(2892);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalArgumentException
      // The String did not match either specified value
      BooleanUtils.toBoolean("[s]b", "__", "N?4>lo!]");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}