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

public class PassingTests {

public void test12218()  throws Throwable  {
    try {
      int[] intArray0 = new int[3];
      intArray0[0] = (-1);
      int int0 = 14;
      int[] intArray1 = new int[2];
      intArray1[0] = 14;
      intArray1[1] = 14;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      int int1 = 0;
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray1);
      int[] intArray2 = multidimensionalCounter1.getSizes();
      int int2 = 30;
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int[] intArray3 = multidimensionalCounter1.getCounts(30);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.new Iterator();
      MultidimensionalCounter multidimensionalCounter2 = new MultidimensionalCounter(intArray2);
      int[] intArray4 = multidimensionalCounter1.getCounts(0);
      int[] intArray5 = multidimensionalCounter0.getCounts(30);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 1 != 2
      multidimensionalCounter0.toString();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10198()  throws Throwable  {
    try {
      int[] intArray0 = new int[3];
      intArray0[0] = (-1);
      int[] intArray1 = new int[2];
      intArray1[0] = 14;
      intArray1[1] = 14;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray1);
      int[] intArray2 = multidimensionalCounter1.getSizes();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int[] intArray3 = multidimensionalCounter1.getCounts(30);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.new Iterator();
      MultidimensionalCounter multidimensionalCounter2 = new MultidimensionalCounter(intArray2);
      int[] intArray4 = multidimensionalCounter1.getCounts(0);
      int[] intArray5 = multidimensionalCounter0.getCounts(30);
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 1 != 2
      multidimensionalCounter0.toString();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1731()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = 242;
      intArray0[1] = 4342;
      intArray0[2] = 14;
      intArray0[3] = 2119;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(2119);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.new Iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator();
      Consumer<Integer> consumer0 = null;
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      multidimensionalCounter_Iterator1.forEachRemaining((Consumer<? super Integer>) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14059()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 1177;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int int0 = multidimensionalCounter0.getSize();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter1.new Iterator();
      int[] intArray1 = multidimensionalCounter_Iterator0.getCounts();
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      MultidimensionalCounter multidimensionalCounter2 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator();
      int[] intArray2 = new int[7];
      intArray2[0] = 1177;
      intArray2[1] = 1177;
      int int1 = 94;
      intArray2[2] = 94;
      intArray2[3] = 1177;
      intArray2[4] = 1177;
      intArray2[5] = 1177;
      intArray2[6] = 1177;
      MultidimensionalCounter multidimensionalCounter3 = null;
      multidimensionalCounter3 = new MultidimensionalCounter(intArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1080()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 4202;
      intArray0[1] = 1266;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int int0 = multidimensionalCounter0.getSize();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.new Iterator();
      int[] intArray1 = multidimensionalCounter_Iterator0.getCounts();
      Integer integer0 = multidimensionalCounter_Iterator0.next();
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      // Declared exception: org.apache.commons.math.exception.OutOfRangeException
      // 4,202 out of [0, 4,201] range
      multidimensionalCounter0.getCount(intArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test510()  throws Throwable  {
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
      MultidimensionalCounter multidimensionalCounter2 = new MultidimensionalCounter(intArray0);
      int[] intArray2 = multidimensionalCounter2.getCounts(1);
      // Undeclared exception: java.lang.UnsupportedOperationException
      // no message in exception (getMessage() returned null)
      multidimensionalCounter_Iterator1.remove();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test825()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = (-1651);
      intArray0[1] = 805;
      intArray0[2] = 1085;
      intArray0[3] = 2;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(2);
      // Declared exception: org.apache.commons.math.exception.OutOfRangeException
      // -1,651 out of [0, -1,652] range
      multidimensionalCounter0.getCount(intArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2737()  throws Throwable  {
    try {
      int[] intArray0 = new int[6];
      intArray0[0] = (-484);
      intArray0[1] = (-484);
      intArray0[3] = 16;
      int[] intArray1 = new int[1];
      intArray1[0] = 16;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      int[] intArray2 = multidimensionalCounter0.getCounts(1);
      String string0 = multidimensionalCounter0.toString();
      int[] intArray3 = multidimensionalCounter0.getSizes();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int int0 = (-1);
      MultidimensionalCounter multidimensionalCounter1 = null;
      multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1728()  throws Throwable  {
    try {
      int[] intArray0 = new int[6];
      intArray0[0] = (-484);
      intArray0[1] = (-484);
      intArray0[3] = 16;
      int[] intArray1 = new int[1];
      intArray1[0] = 16;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray1);
      int[] intArray2 = multidimensionalCounter0.getCounts(1);
      String string0 = multidimensionalCounter0.toString();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int int0 = multidimensionalCounter_Iterator0.getCount();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      multidimensionalCounter_Iterator0.forEachRemaining((Consumer<? super Integer>) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2111()  throws Throwable  {
    try {
      int[] intArray0 = new int[4];
      intArray0[0] = 134;
      intArray0[1] = (-1761);
      intArray0[2] = 1668;
      intArray0[3] = 1211;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1211);
      int int0 = multidimensionalCounter0.getSize();
      int[] intArray2 = new int[8];
      intArray2[0] = 86160504;
      intArray2[1] = 86160504;
      intArray2[2] = 86160504;
      intArray2[3] = 86160504;
      intArray2[4] = 86160504;
      intArray2[5] = 86160504;
      intArray2[6] = 86160504;
      intArray2[7] = 86160504;
      MultidimensionalCounter multidimensionalCounter1 = null;
      multidimensionalCounter1 = new MultidimensionalCounter(intArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2169()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 9996;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      String string0 = multidimensionalCounter0.toString();
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      // Declared exception: org.apache.commons.math.exception.OutOfRangeException
      // 9,996 out of [0, 9,995] range
      multidimensionalCounter0.getCount(intArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test11851()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 10018;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(2);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.new Iterator();
      // Undeclared exception: java.lang.UnsupportedOperationException
      // no message in exception (getMessage() returned null)
      multidimensionalCounter_Iterator0.remove();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5921()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 10018;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getSizes();
      int[] intArray2 = multidimensionalCounter0.getCounts(0);
      int[] intArray3 = multidimensionalCounter0.getCounts(0);
      MultidimensionalCounter multidimensionalCounter1 = null;
      multidimensionalCounter1 = new MultidimensionalCounter(intArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test882()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 10018;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int int0 = multidimensionalCounter0.getDimension();
      int[] intArray1 = multidimensionalCounter0.getSizes();
      int[] intArray2 = multidimensionalCounter0.getSizes();
      int[] intArray3 = multidimensionalCounter0.getCounts(1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      boolean boolean1 = multidimensionalCounter_Iterator0.hasNext();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.new Iterator();
      // Undeclared exception: java.lang.UnsupportedOperationException
      // no message in exception (getMessage() returned null)
      multidimensionalCounter_Iterator1.remove();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10621()  throws Throwable  {
    try {
      int[] intArray0 = new int[3];
      intArray0[0] = 2034;
      intArray0[1] = 137;
      intArray0[2] = 15;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(137);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.new Iterator();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      multidimensionalCounter_Iterator0.forEachRemaining((Consumer<? super Integer>) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10634()  throws Throwable  {
    try {
      int[] intArray0 = new int[3];
      intArray0[0] = 2034;
      int int0 = 137;
      intArray0[1] = 137;
      int int1 = 15;
      intArray0[2] = 15;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(137);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.new Iterator();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      multidimensionalCounter_Iterator0.forEachRemaining((Consumer<? super Integer>) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test10458()  throws Throwable  {
    try {
      int[] intArray0 = new int[3];
      intArray0[0] = 2034;
      intArray0[1] = 137;
      int int0 = 15;
      intArray0[2] = 15;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(137);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.new Iterator();
      // Undeclared exception: java.lang.NullPointerException
      // no message in exception (getMessage() returned null)
      multidimensionalCounter_Iterator0.forEachRemaining((Consumer<? super Integer>) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5768()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      int int0 = 2390;
      intArray0[0] = 2390;
      intArray0[1] = 1139;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1139);
      int int1 = multidimensionalCounter0.getCount(intArray1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int[] intArray2 = multidimensionalCounter_Iterator0.getCounts();
      Spliterator<Integer> spliterator0 = multidimensionalCounter0.spliterator();
      Integer integer0 = multidimensionalCounter_Iterator0.next();
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      int int2 = multidimensionalCounter0.getDimension();
      int[] intArray3 = multidimensionalCounter_Iterator0.getCounts();
      // Undeclared exception: java.lang.ArrayIndexOutOfBoundsException
      // 23842640
      multidimensionalCounter_Iterator0.getCount(23842640);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3826()  throws Throwable  {
    try {
      int[] intArray0 = new int[8];
      intArray0[0] = 1470;
      intArray0[1] = 316257;
      intArray0[2] = (-769);
      intArray0[3] = 2189110;
      intArray0[4] = 237;
      intArray0[5] = (-900);
      intArray0[6] = (-115);
      intArray0[7] = 1;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int int0 = multidimensionalCounter0.getSize();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      MultidimensionalCounter multidimensionalCounter2 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter2.getSizes();
      int[] intArray2 = multidimensionalCounter_Iterator0.getCounts();
      Spliterator<Integer> spliterator0 = multidimensionalCounter0.spliterator();
      Integer integer0 = multidimensionalCounter_Iterator0.next();
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      int[] intArray3 = multidimensionalCounter2.getSizes();
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 1 != 8
      multidimensionalCounter1.toString();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4756()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 2390;
      int int0 = 1139;
      intArray0[1] = 1139;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1139);
      int int1 = multidimensionalCounter0.getCount(intArray1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator();
      int int2 = multidimensionalCounter0.getSize();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter multidimensionalCounter2 = null;
      multidimensionalCounter2 = new MultidimensionalCounter(intArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4755()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 2390;
      intArray0[1] = 1139;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1139);
      int int0 = multidimensionalCounter0.getCount(intArray1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator();
      int int1 = multidimensionalCounter0.getSize();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter multidimensionalCounter2 = null;
      multidimensionalCounter2 = new MultidimensionalCounter(intArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5892()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      int int0 = 2390;
      intArray0[0] = 2390;
      intArray0[1] = 1139;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1139);
      int int1 = multidimensionalCounter0.getCount(intArray1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int[] intArray2 = multidimensionalCounter_Iterator0.getCounts();
      Spliterator<Integer> spliterator0 = multidimensionalCounter0.spliterator();
      Integer integer0 = multidimensionalCounter_Iterator0.next();
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      Spliterator<Integer> spliterator1 = multidimensionalCounter0.spliterator();
      Integer integer1 = multidimensionalCounter_Iterator0.next();
      MultidimensionalCounter multidimensionalCounter1 = null;
      multidimensionalCounter1 = new MultidimensionalCounter(intArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4499()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 2390;
      intArray0[1] = 1139;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1139);
      MultidimensionalCounter multidimensionalCounter1 = null;
      multidimensionalCounter1 = new MultidimensionalCounter(intArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5281()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      intArray0[0] = 2390;
      int int0 = 1158;
      intArray0[1] = 1158;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1158);
      Spliterator<Integer> spliterator0 = multidimensionalCounter0.spliterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.new Iterator();
      Spliterator<Integer> spliterator1 = multidimensionalCounter0.spliterator();
      Integer integer0 = multidimensionalCounter_Iterator0.next();
      // Undeclared exception: java.lang.UnsupportedOperationException
      // no message in exception (getMessage() returned null)
      multidimensionalCounter_Iterator0.remove();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2475()  throws Throwable  {
    try {
      int[] intArray0 = new int[2];
      int int0 = 2390;
      intArray0[0] = 2390;
      intArray0[1] = 1139;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(1139);
      int int1 = multidimensionalCounter0.getCount(intArray1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator();
      int[] intArray2 = multidimensionalCounter_Iterator1.getCounts();
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 1 != 2
      multidimensionalCounter0.toString();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3576()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 7;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(0);
      Spliterator<Integer> spliterator0 = multidimensionalCounter0.spliterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int int0 = multidimensionalCounter0.getDimension();
      int[] intArray2 = multidimensionalCounter0.getSizes();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator();
      Integer integer0 = multidimensionalCounter_Iterator1.next();
      Integer integer1 = multidimensionalCounter_Iterator1.next();
      int int1 = multidimensionalCounter0.getSize();
      // Declared exception: org.apache.commons.math.exception.OutOfRangeException
      // 7 out of [0, 6] range
      multidimensionalCounter0.getCount(intArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test3515()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 7;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.iterator();
      int int0 = multidimensionalCounter0.getDimension();
      int[] intArray2 = multidimensionalCounter0.getSizes();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator();
      int[] intArray3 = multidimensionalCounter_Iterator0.getCounts();
      int int1 = multidimensionalCounter0.getSize();
      int int2 = multidimensionalCounter0.getCount(intArray1);
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator2 = multidimensionalCounter0.iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator3 = multidimensionalCounter0.iterator();
      // Declared exception: org.apache.commons.math.exception.OutOfRangeException
      // 7 out of [0, 6] range
      multidimensionalCounter0.getCount(intArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2386()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 7;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      int[] intArray1 = multidimensionalCounter0.getCounts(0);
      Spliterator<Integer> spliterator0 = multidimensionalCounter1.spliterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter1.iterator();
      int int0 = multidimensionalCounter1.getDimension();
      int[] intArray2 = multidimensionalCounter0.getSizes();
      MultidimensionalCounter multidimensionalCounter2 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter2.iterator();
      int int1 = multidimensionalCounter1.getSize();
      // Declared exception: org.apache.commons.math.exception.OutOfRangeException
      // 7 out of [0, 6] range
      multidimensionalCounter1.getCount(intArray2);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7952()  throws Throwable  {
    try {
      int[] intArray0 = new int[1];
      intArray0[0] = 199;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      int int0 = 1;
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.new Iterator();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter1.new Iterator();
      Integer integer0 = multidimensionalCounter_Iterator1.next();
      Integer integer1 = multidimensionalCounter_Iterator1.next();
      // Undeclared exception: java.lang.UnsupportedOperationException
      // no message in exception (getMessage() returned null)
      multidimensionalCounter_Iterator1.remove();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test38129()  throws Throwable  {
    try {
      int[] intArray0 = new int[5];
      intArray0[0] = 1;
      intArray0[1] = 4089;
      intArray0[2] = (-249);
      intArray0[3] = (-2145680976);
      intArray0[4] = 306;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.new Iterator();
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      boolean boolean0 = multidimensionalCounter_Iterator0.hasNext();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.new Iterator();
      MultidimensionalCounter multidimensionalCounter1 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator2 = multidimensionalCounter1.new Iterator();
      boolean boolean1 = multidimensionalCounter_Iterator0.hasNext();
      int int0 = (-2423);
      // Declared exception: org.apache.commons.math.exception.OutOfRangeException
      // 1 out of [0, 0] range
      multidimensionalCounter1.getCount(intArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17442()  throws Throwable  {
    try {
      int[] intArray0 = new int[5];
      intArray0[0] = 1;
      intArray0[1] = 4089;
      intArray0[2] = 306;
      intArray0[3] = (-2145680976);
      intArray0[4] = 306;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.new Iterator();
      int[] intArray1 = multidimensionalCounter0.getCounts(306);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator();
      boolean boolean0 = multidimensionalCounter_Iterator1.hasNext();
      int[] intArray2 = multidimensionalCounter0.getCounts(1);
      int[] intArray3 = multidimensionalCounter0.getSizes();
      // Undeclared exception: org.apache.commons.math.exception.DimensionMismatchException
      // 1 != 5
      multidimensionalCounter0.toString();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test137()  throws Throwable  {
    try {
      int[] intArray0 = new int[5];
      intArray0[0] = 1;
      intArray0[1] = 1;
      intArray0[2] = 1;
      intArray0[3] = 4073;
      intArray0[4] = 4073;
      MultidimensionalCounter multidimensionalCounter0 = new MultidimensionalCounter(intArray0);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator0 = multidimensionalCounter0.new Iterator();
      int[] intArray1 = multidimensionalCounter0.getCounts(1);
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator1 = multidimensionalCounter0.iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator2 = multidimensionalCounter0.new Iterator();
      MultidimensionalCounter.Iterator multidimensionalCounter_Iterator3 = multidimensionalCounter0.iterator();
      int[] intArray2 = multidimensionalCounter0.getSizes();
      boolean boolean0 = multidimensionalCounter_Iterator2.hasNext();
      Integer integer0 = new Integer(4073);
      MultidimensionalCounter multidimensionalCounter1 = null;
      multidimensionalCounter1 = new MultidimensionalCounter(intArray1);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}