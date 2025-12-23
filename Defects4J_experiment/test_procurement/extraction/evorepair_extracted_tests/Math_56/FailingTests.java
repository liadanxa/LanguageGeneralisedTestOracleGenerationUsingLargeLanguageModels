// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.lang.System;
import java.util.Spliterator;
import java.util.function.Consumer;
import org.apache.commons.math.util.MultidimensionalCounter;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class FailingTests {

public void test23693()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1);
      intArray0[1] = (-1);
      intArray0[2] = (-598);
      intArray0[3] = 2140110848;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int[] intArray1 = multidimensionalCounter_Iterator0.getCounts();
      int[] intArray2 = multidimensionalCounter0.getSizes();
      int[] intArray3 = multidimensionalCounter0.getCounts(1);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // -598 out of [0, 113,967,104] range
      multidimensionalCounter0.getCounts((-598));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test23565()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1);
      intArray0[1] = (-1);
      intArray0[2] = (-598);
      intArray0[3] = 2140110848;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int[] intArray1 = multidimensionalCounter_Iterator0.getCounts();
      int[] intArray2 = multidimensionalCounter0.getCounts(1);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // 2,140,110,848 out of [0, 113,967,104] range
      multidimensionalCounter0.getCounts(2140110848);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18214()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1);
      intArray0[1] = (-1);
      intArray0[2] = (-598);
      intArray0[3] = 2140110848;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int[] intArray1 = multidimensionalCounter_Iterator0.getCounts();
      int[] intArray2 = multidimensionalCounter0.getCounts(1);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // -598 out of [0, 113,967,104] range
      multidimensionalCounter0.getCounts((-598));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test21622()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-6);
      intArray0[1] = (-6);
      intArray0[2] = 1109517808;
      intArray0[3] = 2140110848;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(10918);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test840()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1);
      intArray0[1] = 1109517808;
      intArray0[2] = (-598);
      intArray0[3] = 2140110848;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(1500);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15364()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-6);
      intArray0[1] = (-6);
      intArray0[2] = 1109517808;
      intArray0[3] = 2140110848;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      multidimensionalCounter0.getCounts(1109517808);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14206()  throws Throwable  {
    try {
      int[] intArray0 = new int[3];
      intArray0[0] = (-3157);
      intArray0[1] = 134;
      intArray0[2] = (-3405);
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = new int[3];
      intArray1[0] = (-3405);
      intArray1[1] = 134;
      intArray1[2] = (-3405);
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter multidimensionalCounter2 = new MultidimensionalCounter(intArray1);
      int[] intArray2 = multidimensionalCounter2.getSizes();
      MultidimensionalCounter multidimensionalCounter3 = new MultidimensionalCounter(intArray2);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter3.iterator();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      multidimensionalCounter2.getCounts(138);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14077()  throws Throwable  {
    try {
      int[] intArray0 = new int[3];
      intArray0[0] = (-6);
      intArray0[1] = (-6);
      intArray0[2] = 1109517808;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      multidimensionalCounter0.getCounts(1109517808);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14056()  throws Throwable  {
    try {
      int[] intArray0 = new int[3];
      intArray0[0] = (-3157);
      intArray0[1] = 134;
      int int0 = (-3405);
      intArray0[2] = (-3405);
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = new int[3];
      intArray1[0] = (-3405);
      intArray1[1] = 134;
      intArray1[2] = (-3405);
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray1);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      multidimensionalCounter1.getCounts(134);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13946()  throws Throwable  {
    try {
      int[] intArray0 = new int[3];
      intArray0[0] = (-3157);
      intArray0[1] = 134;
      intArray0[2] = (-3405);
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = new int[3];
      intArray1[0] = (-3405);
      intArray1[1] = 134;
      intArray1[2] = (-3405);
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray1);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      multidimensionalCounter1.getCounts(134);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5168()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1);
      intArray0[1] = 1109517808;
      intArray0[2] = (-598);
      intArray0[3] = 2140110848;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      multidimensionalCounter0.getCounts(48535758);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14232()  throws Throwable  {
    try {
      int[] intArray0 = new int[8];
      intArray0[6] = 2064;
      intArray0[4] = (-174);
      intArray0[2] = 2064;
      intArray0[3] = 484;
      intArray0[4] = 2064;
      intArray0[5] = 180;
      intArray0[6] = 0;
      int[] intArray1 = new int[1];
      intArray1[0] = 2064;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(484);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12947()  throws Throwable  {
    try {
      int[] intArray0 = new int[8];
      intArray0[6] = 2064;
      intArray0[1] = (-190);
      intArray0[2] = 2064;
      intArray0[3] = 484;
      intArray0[4] = 2064;
      intArray0[5] = 180;
      intArray0[6] = 0;
      int[] intArray1 = new int[1];
      intArray1[0] = 2064;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      int[] intArray2 = multidimensionalCounter0.getSizes();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter1.iterator();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter1.getCounts(64);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12904()  throws Throwable  {
    try {
      int[] intArray0 = new int[8];
      intArray0[6] = 2064;
      intArray0[4] = (-190);
      intArray0[2] = 2064;
      intArray0[3] = 484;
      intArray0[4] = 2064;
      intArray0[5] = 180;
      intArray0[6] = 0;
      int[] intArray1 = new int[1];
      intArray1[0] = 2064;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      String string0 = multidimensionalCounter0.toString();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(484);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11897()  throws Throwable  {
    try {
      int[] intArray0 = new int[8];
      intArray0[6] = 2064;
      intArray0[4] = (-190);
      intArray0[2] = 2064;
      intArray0[3] = 484;
      intArray0[4] = 2064;
      intArray0[5] = 180;
      intArray0[6] = 0;
      int[] intArray1 = new int[1];
      intArray1[0] = 2064;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(177);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11042()  throws Throwable  {
    try {
      int[] intArray0 = new int[8];
      intArray0[6] = 2064;
      intArray0[4] = (-190);
      intArray0[2] = 2064;
      intArray0[3] = 484;
      intArray0[4] = 2064;
      intArray0[5] = 180;
      intArray0[6] = 0;
      int[] intArray1 = new int[1];
      intArray1[0] = 2064;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(484);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4761()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-6);
      intArray0[1] = (-6);
      intArray0[2] = (-6);
      intArray0[3] = 2140110848;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(48685443);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test9692()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-6);
      intArray0[1] = (-6);
      intArray0[2] = (-6);
      intArray0[3] = 2140110848;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(48685443);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14330()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1);
      intArray0[1] = (-1);
      intArray0[2] = (-1);
      intArray0[3] = (-1);
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // 69 out of [0, 1] range
      multidimensionalCounter1.getCounts(69);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14235()  throws Throwable  {
    try {
      int[] intArray0 = new int[3];
      intArray0[0] = 628;
      intArray0[1] = 189;
      intArray0[2] = 808;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(808);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // -234 out of [0, 95,903,136] range
      multidimensionalCounter0.getCounts((-234));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13945()  throws Throwable  {
    try {
      int[] intArray0 = new int[3];
      intArray0[0] = (-1);
      int[] intArray1 = new int[2];
      intArray1[0] = 10;
      intArray1[1] = 10;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // 2,274 out of [0, 100] range
      multidimensionalCounter0.getCounts(2274);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11313()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1);
      intArray0[1] = 1109517808;
      intArray0[2] = (-598);
      intArray0[3] = 2140110848;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13591()  throws Throwable  {
    try {
      int[] intArray0 = new int[3];
      intArray0[0] = (-1);
      int[] intArray1 = new int[2];
      intArray1[0] = 14;
      intArray1[1] = 14;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      int[] intArray2 = multidimensionalCounter0.getCounts(14);
      int[] intArray3 = multidimensionalCounter0.getCounts(71);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // 1,566 out of [0, 196] range
      multidimensionalCounter0.getCounts(1566);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11238()  throws Throwable  {
    try {
      int[] intArray0 = new int[8];
      intArray0[6] = 2064;
      intArray0[4] = (-190);
      intArray0[2] = 2064;
      intArray0[3] = 484;
      intArray0[4] = 2064;
      intArray0[5] = 180;
      intArray0[6] = 0;
      int[] intArray1 = new int[1];
      intArray1[0] = 2064;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(180);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test13634()  throws Throwable  {
    try {
      int[] intArray0 = new int[3];
      intArray0[0] = (-6);
      intArray0[1] = (-6);
      intArray0[2] = 1109517808;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(272);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7253()  throws Throwable  {
    try {
      int[] intArray0 = new int[3];
      intArray0[0] = (-1);
      int[] intArray1 = new int[2];
      intArray1[0] = 14;
      intArray1[1] = 14;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      int[] intArray2 = multidimensionalCounter0.getCounts(0);
      int[] intArray3 = multidimensionalCounter0.getCounts(14);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // 2,119 out of [0, 196] range
      multidimensionalCounter0.getCounts(2119);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14271()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-6);
      intArray0[1] = (-6);
      intArray0[2] = (-6);
      intArray0[3] = 2140110848;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int int0 = multidimensionalCounter0.getSize();
      int[] intArray1 = multidimensionalCounter0.getCounts(0);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // 1,592,524,800 out of [0, 1,592,524,800] range
      multidimensionalCounter0.getCounts(1592524800);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12312()  throws Throwable  {
    try {
      int[] intArray0 = new int[3];
      intArray0[0] = (-6);
      intArray0[1] = (-6);
      intArray0[2] = 1109517808;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      multidimensionalCounter0.getCounts(1109517808);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14110()  throws Throwable  {
    try {
      int[] intArray0 = new int[8];
      intArray0[6] = 2064;
      intArray0[4] = (-190);
      intArray0[2] = 2064;
      intArray0[3] = 484;
      intArray0[4] = 2064;
      intArray0[5] = 180;
      intArray0[6] = 180;
      int[] intArray1 = new int[1];
      intArray1[0] = 2064;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // 2,064 out of [0, 2,064] range
      multidimensionalCounter0.getCounts(2064);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4676()  throws Throwable  {
    try {
      int[] intArray0 = new int[3];
      intArray0[0] = (-1);
      int int0 = 14;
      int[] intArray1 = new int[2];
      intArray1[0] = 14;
      intArray1[1] = 14;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // 2,119 out of [0, 196] range
      multidimensionalCounter0.getCounts(2119);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2861()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1);
      intArray0[1] = 1109517808;
      intArray0[2] = (-598);
      intArray0[3] = 2140110848;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      multidimensionalCounter1.getCounts(48535758);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2234()  throws Throwable  {
    try {
      int[] intArray0 = new int[5];
      intArray0[0] = (-1);
      intArray0[1] = 2;
      intArray0[2] = 220;
      intArray0[3] = 313;
      intArray0[4] = (-49755300);
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      multidimensionalCounter0.getCounts(220);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test966()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1);
      intArray0[1] = 1109517808;
      intArray0[2] = (-598);
      intArray0[3] = 2140110848;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // 1,109,517,808 out of [0, 179,306,496] range
      multidimensionalCounter0.getCounts(1109517808);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test793()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-6);
      intArray0[1] = (-6);
      intArray0[2] = 1109517808;
      intArray0[3] = 2140110848;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Spliterator<Integer> spliterator0 = multidimensionalCounter0.spliterator();
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(10918);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test750()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1);
      intArray0[1] = 1109517808;
      intArray0[2] = (-598);
      intArray0[3] = 2140110848;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // -2,024,806,450 out of [0, 179,306,496] range
      multidimensionalCounter0.getCounts((-2024806450));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test131()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1);
      intArray0[1] = 1109517808;
      intArray0[2] = (-598);
      intArray0[3] = 2140110848;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // -1 out of [0, 179,306,496] range
      multidimensionalCounter0.getCounts((-1));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6363()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 1155;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // -866 out of [0, 1,155] range
      multidimensionalCounter0.getCounts((-866));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-6);
      intArray0[1] = (-6);
      intArray0[2] = 1109517808;
      intArray0[3] = 2140110848;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(10918);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29726()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 4108;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(4108);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator2 = multidimensionalCounter1.new Iterator();
      boolean boolean0 = multidimensionalCounter_Iterator1.hasNext();
      Integer integer1 = multidimensionalCounter_Iterator1.next();
      boolean boolean1 = multidimensionalCounter_Iterator0.hasNext();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator3 = multidimensionalCounter0.new Iterator();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter1.getCounts(1817);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test72320()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 1;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      Integer integer1 = multidimensionalCounter_Iterator0.next();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter1.getCounts(0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator2 = multidimensionalCounter1.iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator3 = multidimensionalCounter1.new Iterator();
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      Integer integer2 = new Integer(1);
      Integer integer3 = multidimensionalCounter_Iterator0.next();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // 1 out of [0, 1] range
      multidimensionalCounter0.getCounts(1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test70083()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 1;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      Integer integer1 = multidimensionalCounter_Iterator0.next();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter1.getCounts(0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator2 = multidimensionalCounter1.iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator3 = multidimensionalCounter1.new Iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator4 = multidimensionalCounter0.new Iterator();
      Integer integer2 = multidimensionalCounter_Iterator4.next();
      boolean boolean0 = multidimensionalCounter_Iterator4.hasNext();
      Integer integer3 = new Integer(1049);
      MultidimensionalCounter multidimensionalCounter2 = new MultidimensionalCounter(intArray0);
      Integer integer4 = multidimensionalCounter_Iterator1.next();
      boolean boolean1 = multidimensionalCounter_Iterator3.hasNext();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // 1,444 out of [0, 1] range
      multidimensionalCounter0.getCounts(1444);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test27786()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 1;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      Integer integer1 = multidimensionalCounter_Iterator0.next();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter1.getCounts(0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator2 = multidimensionalCounter1.iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator3 = multidimensionalCounter1.new Iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator4 = multidimensionalCounter0.new Iterator();
      Integer integer2 = multidimensionalCounter_Iterator4.next();
      boolean boolean0 = multidimensionalCounter_Iterator4.hasNext();
      Integer integer3 = new Integer(1049);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // -2,592 out of [0, 1] range
      multidimensionalCounter0.getCounts((-2592));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test68021()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 1112;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(276);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test71054()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 1099;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      Integer integer0 = Integer.valueOf(1099);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(136);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test15020()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 1177;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter multidimensionalCounter2 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter2.iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter2.new Iterator();
      boolean boolean0 = multidimensionalCounter_Iterator1.hasNext();
      int int0 = multidimensionalCounter1.getSize();
      int[] intArray1 = multidimensionalCounter1.getSizes();
      MultidimensionalCounter multidimensionalCounter3 = new MultidimensionalCounter(intArray1);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // 1,177 out of [0, 1,177] range
      multidimensionalCounter3.getCounts(1177);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3674()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 1266;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int int0 = multidimensionalCounter0.getSize();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // 1,266 out of [0, 1,266] range
      multidimensionalCounter1.getCounts(1266);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3380()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 4184;
      intArray0[1] = 1266;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int int0 = multidimensionalCounter0.getSize();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // 17,656,804 out of [0, 5,296,944] range
      multidimensionalCounter0.getCounts(17656804);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3027()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 4202;
      intArray0[1] = 1266;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Spliterator<Integer> spliterator0 = multidimensionalCounter0.spliterator();
      int int0 = multidimensionalCounter0.getSize();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int int1 = multidimensionalCounter_Iterator0.getCount();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // -1,775 out of [0, 5,319,732] range
      multidimensionalCounter0.getCounts((-1775));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1220;
      intArray0[1] = 4130;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(1220);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6971()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 1220;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(16);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8899()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 4108;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(4108);
      Integer integer1 = new Integer(116);
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter1.iterator();
      int[] intArray1 = multidimensionalCounter1.getCounts(0);
      int[] intArray2 = multidimensionalCounter0.getCounts(1);
      int[] intArray3 = multidimensionalCounter_Iterator0.getCounts();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter1.getCounts(157);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7449()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 4108;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(4108);
      Integer integer1 = new Integer(116);
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter1.iterator();
      int[] intArray1 = multidimensionalCounter1.getCounts(0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter1.getCounts(2525);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6007()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      int[] intArray1 = new int[4];
      intArray1[0] = (-49546035);
      intArray1[1] = 1;
      intArray1[2] = 122;
      intArray1[3] = (-49675528);
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      Integer integer0 = new Integer(1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      multidimensionalCounter0.getCounts(775);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5820()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      int[] intArray1 = new int[4];
      int int0 = (-49546035);
      intArray1[0] = (-49546035);
      intArray1[1] = 1;
      int int1 = 122;
      intArray1[2] = 122;
      intArray1[3] = (-49675528);
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int[] intArray2 = multidimensionalCounter0.getSizes();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray1);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      multidimensionalCounter0.getCounts(1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5811()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      int[] intArray1 = new int[4];
      intArray1[0] = (-49546035);
      intArray1[1] = 1;
      int int0 = 122;
      intArray1[2] = 122;
      intArray1[3] = (-49675528);
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      Integer integer0 = new Integer(4128);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int[] intArray2 = multidimensionalCounter0.getSizes();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray1);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      multidimensionalCounter0.getCounts(1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5579()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      int[] intArray1 = new int[4];
      int int0 = (-49546035);
      intArray1[0] = (-49546035);
      intArray1[1] = 1;
      int int1 = 122;
      intArray1[2] = 122;
      intArray1[3] = (-49675528);
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      Integer integer0 = new Integer(4128);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int[] intArray2 = multidimensionalCounter0.getSizes();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray1);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      multidimensionalCounter0.getCounts(1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4669()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      int[] intArray1 = new int[4];
      intArray1[0] = (-49546035);
      intArray1[1] = 1;
      intArray1[2] = 122;
      intArray1[3] = (-49675528);
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      Integer integer0 = new Integer(1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      multidimensionalCounter0.getCounts(122);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8829()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 4108;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(4108);
      Integer integer1 = new Integer(116);
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter1.iterator();
      int[] intArray1 = multidimensionalCounter1.getCounts(0);
      int int0 = multidimensionalCounter1.getCount(intArray1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator();
      Spliterator<Integer> spliterator0 = multidimensionalCounter1.spliterator();
      int[] intArray2 = multidimensionalCounter0.getCounts(1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator2 = multidimensionalCounter1.iterator();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // -2,063,320,711 out of [0, 4,108] range
      multidimensionalCounter0.getCounts((-2063320711));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7276()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 4108;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(4108);
      Integer integer1 = new Integer(116);
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter1.iterator();
      int[] intArray1 = multidimensionalCounter1.getCounts(0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator();
      int[] intArray2 = multidimensionalCounter0.getCounts(1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator2 = multidimensionalCounter1.iterator();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // -2,063,320,711 out of [0, 4,108] range
      multidimensionalCounter0.getCounts((-2063320711));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8864()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 1220;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(16);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2876()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      int[] intArray1 = new int[4];
      int int0 = (-49546035);
      intArray1[0] = (-49546035);
      intArray1[1] = 1;
      int int1 = 122;
      intArray1[2] = 122;
      intArray1[3] = (-49675528);
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      Integer integer0 = new Integer(4128);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray1);
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      multidimensionalCounter0.getCounts(1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1222()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 4108;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(4108);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // -1,798 out of [0, 4,108] range
      multidimensionalCounter0.getCounts((-1798));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test739()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 4108;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(4108);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // 4,108 out of [0, 4,108] range
      multidimensionalCounter1.getCounts(4108);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3_dup1()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 4108;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(4108);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator2 = multidimensionalCounter1.new Iterator();
      boolean boolean0 = multidimensionalCounter_Iterator1.hasNext();
      Integer integer1 = multidimensionalCounter_Iterator1.next();
      boolean boolean1 = multidimensionalCounter_Iterator0.hasNext();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator3 = multidimensionalCounter0.new Iterator();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter1.getCounts(1817);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6_dup1()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 1112;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(276);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5379()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 4108;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(4108);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator();
      MultidimensionalCounter multidimensionalCounter2 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // 4,108 out of [0, 4,108] range
      multidimensionalCounter1.getCounts(4108);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5349()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 4108;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(4108);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator2 = multidimensionalCounter1.new Iterator();
      boolean boolean0 = multidimensionalCounter_Iterator1.hasNext();
      Integer integer1 = multidimensionalCounter_Iterator1.next();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // -3,584 out of [0, 4,108] range
      multidimensionalCounter0.getCounts((-3584));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5751()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 4108;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(4108);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter1.getCounts(1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(2521);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5683()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 1099;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(191);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3813()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 4108;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator2 = multidimensionalCounter0.new Iterator();
      boolean boolean0 = multidimensionalCounter_Iterator1.hasNext();
      Integer integer0 = multidimensionalCounter_Iterator1.next();
      boolean boolean1 = multidimensionalCounter_Iterator0.hasNext();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(1817);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3810()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 4108;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(4108);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter multidimensionalCounter2 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter2.iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator2 = multidimensionalCounter2.new Iterator();
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      Integer integer1 = multidimensionalCounter_Iterator0.next();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator3 = multidimensionalCounter0.iterator();
      boolean boolean1 = multidimensionalCounter_Iterator3.hasNext();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter1.getCounts(1410);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test693()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 1099;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      Integer integer0 = Integer.valueOf(1099);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(136);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1476()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 1220;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(1220);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(87);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1593()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 4108;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(32);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test653()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 4108;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(4108);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator2 = multidimensionalCounter1.new Iterator();
      boolean boolean0 = multidimensionalCounter_Iterator1.hasNext();
      Integer integer1 = multidimensionalCounter_Iterator1.next();
      boolean boolean1 = multidimensionalCounter_Iterator0.hasNext();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator3 = multidimensionalCounter0.new Iterator();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter1.getCounts(1817);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test483()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 4108;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(4108);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      Spliterator<Integer> spliterator0 = multidimensionalCounter0.spliterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator2 = multidimensionalCounter1.new Iterator();
      boolean boolean0 = multidimensionalCounter_Iterator1.hasNext();
      Integer integer1 = multidimensionalCounter_Iterator1.next();
      boolean boolean1 = multidimensionalCounter_Iterator0.hasNext();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator3 = multidimensionalCounter0.new Iterator();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter1.getCounts(1817);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test397()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 1;
      intArray0[1] = 4108;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(4108);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator2 = multidimensionalCounter0.new Iterator();
      boolean boolean0 = multidimensionalCounter_Iterator1.hasNext();
      Integer integer1 = multidimensionalCounter_Iterator1.next();
      boolean boolean1 = multidimensionalCounter_Iterator0.hasNext();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(1817);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3879()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 1220;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(16);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1948()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 1099;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      Integer integer0 = Integer.valueOf(1099);
      Spliterator<Integer> spliterator0 = multidimensionalCounter0.spliterator();
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      boolean boolean1 = multidimensionalCounter_Iterator0.hasNext();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.new Iterator();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // -1,112 out of [0, 1,099] range
      multidimensionalCounter1.getCounts((-1112));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test974()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 1099;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      Integer integer0 = multidimensionalCounter_Iterator0.next();
      Integer integer1 = multidimensionalCounter_Iterator0.next();
      int int0 = multidimensionalCounter0.getDimension();
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // 2,693 out of [0, 1,099] range
      multidimensionalCounter0.getCounts(2693);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6_dup2()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 1112;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(276);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12678()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1667);
      intArray0[1] = 777;
      intArray0[2] = 1085;
      intArray0[3] = 2;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(2);
      int[] intArray2 = multidimensionalCounter0.getCounts(777);
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter1.new Iterator();
      int[] intArray3 = multidimensionalCounter_Iterator0.getCounts();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator();
      int[] intArray4 = multidimensionalCounter_Iterator1.getCounts();
      boolean boolean0 = multidimensionalCounter_Iterator1.hasNext();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // -911 out of [0, 1,484,255,266] range
      multidimensionalCounter1.getCounts((-911));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33698()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1651);
      intArray0[1] = (-1651);
      intArray0[2] = 1046;
      intArray0[3] = 2;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.new Iterator();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter1.new Iterator();
      boolean boolean0 = multidimensionalCounter_Iterator1.hasNext();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // -1,651 out of [0, 1,407,408,396] range
      multidimensionalCounter1.getCounts((-1651));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33656()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1651);
      intArray0[1] = (-1651);
      intArray0[2] = 1046;
      intArray0[3] = 2;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.new Iterator();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter1.new Iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator2 = multidimensionalCounter1.iterator();
      boolean boolean0 = multidimensionalCounter_Iterator2.hasNext();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator3 = multidimensionalCounter1.iterator();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // -4,659 out of [0, 1,407,408,396] range
      multidimensionalCounter0.getCounts((-4659));
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32566()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 624;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      int[] intArray2 = multidimensionalCounter0.getCounts(1);
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray2);
      MultidimensionalCounter multidimensionalCounter2 = new MultidimensionalCounter(intArray1);
      int[] intArray3 = multidimensionalCounter2.getSizes();
      int[] intArray4 = multidimensionalCounter2.getSizes();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter1.iterator();
      Integer integer0 = Integer.valueOf(1);
      Integer integer1 = multidimensionalCounter_Iterator0.next();
      String string0 = multidimensionalCounter1.toString();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter1.new Iterator();
      boolean boolean0 = multidimensionalCounter_Iterator1.hasNext();
      MultidimensionalCounter multidimensionalCounter3 = new MultidimensionalCounter(intArray0);
      int int0 = multidimensionalCounter0.getCount(intArray3);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter3.getCounts(18);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test31718()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 624;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      int[] intArray2 = multidimensionalCounter0.getCounts(1);
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray2);
      MultidimensionalCounter multidimensionalCounter2 = new MultidimensionalCounter(intArray1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter1.iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator();
      Integer integer0 = new Integer(730);
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(163);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29697()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 617;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.new Iterator();
      Spliterator<Integer> spliterator0 = multidimensionalCounter0.spliterator();
      Integer integer0 = multidimensionalCounter_Iterator0.next();
      Integer integer1 = multidimensionalCounter_Iterator0.next();
      int[] intArray1 = multidimensionalCounter0.getCounts(0);
      Integer integer2 = multidimensionalCounter_Iterator0.next();
      Integer integer3 = multidimensionalCounter_Iterator0.next();
      Integer integer4 = new Integer(617);
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      int int0 = multidimensionalCounter0.getSize();
      int int1 = multidimensionalCounter0.getCount(intArray1);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(273);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32147()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1645);
      intArray0[1] = 805;
      intArray0[2] = 805;
      intArray0[3] = 805;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(805);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int[] intArray2 = multidimensionalCounter_Iterator0.getCounts();
      int[] intArray3 = multidimensionalCounter_Iterator0.getCounts();
      Integer integer0 = new Integer(805);
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      int[] intArray4 = multidimensionalCounter0.getSizes();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(2930);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30095()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1645);
      intArray0[1] = 805;
      intArray0[2] = 805;
      intArray0[3] = 805;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(805);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int[] intArray2 = multidimensionalCounter_Iterator0.getCounts();
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      boolean boolean1 = multidimensionalCounter_Iterator0.hasNext();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(80);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29609()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1645);
      intArray0[1] = 805;
      intArray0[2] = 805;
      intArray0[3] = 805;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(805);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int[] intArray2 = multidimensionalCounter_Iterator0.getCounts();
      Integer integer0 = new Integer(805);
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      int[] intArray3 = multidimensionalCounter0.getSizes();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(2930);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33356()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1651);
      intArray0[1] = (-1651);
      intArray0[2] = 1046;
      intArray0[3] = 2;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.new Iterator();
      Integer integer0 = multidimensionalCounter_Iterator0.next();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator();
      // Undeclared exception: org.evosuite.runtime.TooManyResourcesException
      // Loop has been executed more times than the allowed 10000
      multidimensionalCounter1.getCounts(399);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test23244()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 624;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      int[] intArray2 = multidimensionalCounter0.getCounts(1);
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray2);
      MultidimensionalCounter multidimensionalCounter2 = new MultidimensionalCounter(intArray1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter1.iterator();
      Integer integer0 = multidimensionalCounter_Iterator0.next();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter1.iterator();
      Integer integer1 = new Integer(730);
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(154);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33515()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1645);
      intArray0[1] = 805;
      intArray0[2] = 805;
      intArray0[3] = 805;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(805);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int[] intArray2 = multidimensionalCounter_Iterator0.getCounts();
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(3103);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33811()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 624;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.new Iterator();
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(160);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33359()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1645);
      intArray0[1] = 805;
      intArray0[2] = 805;
      intArray0[3] = 805;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Integer integer0 = new Integer(1847);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(6);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32973()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 624;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(18);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33320()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 636;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(353);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test18954()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 617;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      int[] intArray2 = multidimensionalCounter0.getCounts(1);
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray2);
      MultidimensionalCounter multidimensionalCounter2 = new MultidimensionalCounter(intArray1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter2.new Iterator();
      int[] intArray3 = multidimensionalCounter_Iterator0.getCounts();
      Integer integer0 = multidimensionalCounter_Iterator0.next();
      Integer integer1 = new Integer(2914);
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      int int0 = multidimensionalCounter0.getSize();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // 617 out of [0, 617] range
      multidimensionalCounter0.getCounts(617);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4835()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 617;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.new Iterator();
      int[] intArray1 = multidimensionalCounter_Iterator0.getCounts();
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      // Undeclared exception: org.apache.commons.math.exception.OutOfRangeException
      // 617 out of [0, 617] range
      multidimensionalCounter0.getCounts(617);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2931()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 617;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      Spliterator<Integer> spliterator0 = multidimensionalCounter0.spliterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.new Iterator();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      multidimensionalCounter0.getCounts(49);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}