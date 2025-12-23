// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.lang.System;
import org.apache.commons.lang.time.StopWatch;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class FailingTests {

public void test5813()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2343()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      long long0 = stopWatch0.getTime();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test57576()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      long long0 = stopWatch0.getTime();
      stopWatch1.start();
      stopWatch1.reset();
      stopWatch1.start();
      stopWatch0.stop();
      StopWatch stopWatch2 = new StopWatch();
      stopWatch1.suspend();
      stopWatch2.start();
      stopWatch2.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test56714()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      String string0 = stopWatch0.toString();
      long long0 = stopWatch0.getTime();
      stopWatch0.start();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test56028()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      long long0 = stopWatch0.getTime();
      stopWatch1.reset();
      stopWatch1.start();
      stopWatch1.reset();
      stopWatch1.start();
      stopWatch0.stop();
      StopWatch stopWatch2 = new StopWatch();
      stopWatch1.suspend();
      stopWatch2.start();
      stopWatch2.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch2.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test55158()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      long long0 = stopWatch0.getTime();
      stopWatch1.reset();
      stopWatch1.reset();
      stopWatch1.start();
      stopWatch0.stop();
      StopWatch stopWatch2 = new StopWatch();
      stopWatch1.suspend();
      stopWatch2.start();
      stopWatch2.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch2.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test48778()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      long long0 = stopWatch0.getTime();
      stopWatch1.reset();
      stopWatch1.start();
      stopWatch1.reset();
      stopWatch1.start();
      stopWatch0.stop();
      StopWatch stopWatch2 = new StopWatch();
      stopWatch1.suspend();
      stopWatch2.start();
      stopWatch2.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test59452()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      String string0 = stopWatch0.toString();
      StopWatch stopWatch1 = new StopWatch();
      String string1 = stopWatch0.toString();
      long long0 = stopWatch0.getTime();
      stopWatch1.reset();
      stopWatch1.start();
      stopWatch0.stop();
      StopWatch stopWatch2 = new StopWatch();
      stopWatch1.suspend();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch2.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test58955()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      String string0 = stopWatch0.toString();
      long long0 = stopWatch0.getTime();
      stopWatch1.reset();
      stopWatch1.start();
      stopWatch1.reset();
      StopWatch stopWatch2 = new StopWatch();
      stopWatch2.reset();
      stopWatch2.start();
      stopWatch2.stop();
      StopWatch stopWatch3 = new StopWatch();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch3.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test58657()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      String string0 = stopWatch0.toString();
      long long0 = stopWatch0.getTime();
      stopWatch1.reset();
      stopWatch1.start();
      stopWatch0.stop();
      StopWatch stopWatch2 = new StopWatch();
      stopWatch1.suspend();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch2.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test49779()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      long long0 = stopWatch0.getTime();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch0.reset();
      stopWatch1.start();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34607()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.split();
      stopWatch0.suspend();
      stopWatch0.unsplit();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35466()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      StopWatch stopWatch1 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32671()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch0.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test27567()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      StopWatch stopWatch1 = new StopWatch();
      String string0 = stopWatch1.toString();
      stopWatch0.start();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test31583()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      String string0 = stopWatch1.toString();
      long long0 = stopWatch1.getTime();
      stopWatch1.start();
      stopWatch1.split();
      stopWatch1.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35371()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8498()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.split();
      String string0 = stopWatch0.toSplitString();
      stopWatch0.suspend();
      stopWatch0.unsplit();
      long long0 = stopWatch0.getTime();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test6749()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      long long0 = stopWatch0.getTime();
      String string0 = stopWatch0.toString();
      stopWatch0.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32784()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.suspend();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test31579()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch0.stop();
      String string0 = stopWatch1.toString();
      stopWatch1.start();
      stopWatch1.suspend();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test28519()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch0.suspend();
      stopWatch1.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1580()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      long long0 = stopWatch0.getTime();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36702()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      StopWatch stopWatch1 = new StopWatch();
      StopWatch stopWatch2 = new StopWatch();
      String string0 = stopWatch2.toString();
      long long0 = stopWatch2.getTime();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33027()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      StopWatch stopWatch1 = new StopWatch();
      String string0 = stopWatch1.toString();
      long long0 = stopWatch0.getTime();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34498()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.suspend();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34815()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch0.suspend();
      stopWatch1.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4459()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test20()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24998()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch0.stop();
      stopWatch1.start();
      stopWatch1.suspend();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32522()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test26529()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.suspend();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test31846()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test31540()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32581()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.split();
      stopWatch0.suspend();
      stopWatch0.unsplit();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4416()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.split();
      stopWatch0.suspend();
      long long0 = stopWatch0.getTime();
      stopWatch0.unsplit();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockRuntimeException
      // [Defects4J_BugReport_Violation]
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35159()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      String string0 = stopWatch1.toString();
      stopWatch1.start();
      stopWatch0.suspend();
      String string1 = stopWatch0.toString();
      stopWatch1.stop();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test24910()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32967()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35228()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35107()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      long long0 = stopWatch0.getTime();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35685()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop_original();
      StopWatch stopWatch1 = new StopWatch();
      long long0 = stopWatch1.getTime();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34974()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test31962()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      String string0 = stopWatch0.toString();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35426()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      long long0 = stopWatch1.getTime();
      stopWatch1.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35380()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test17885()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      String string0 = stopWatch1.toString();
      stopWatch0.stop();
      stopWatch1.suspend();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test25042()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      StopWatch stopWatch2 = new StopWatch();
      String string0 = stopWatch2.toString();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch2.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29697()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      String string0 = stopWatch1.toString();
      stopWatch1.stop();
      stopWatch0.suspend();
      StopWatch stopWatch2 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch2.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test58()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33846()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      long long0 = stopWatch0.getTime();
      stopWatch0.start();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32054()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.stop();
      stopWatch0.stop();
      long long0 = stopWatch0.getTime();
      StopWatch stopWatch2 = new StopWatch();
      stopWatch2.reset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22951()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      long long0 = stopWatch0.getTime();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32824()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33643()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      String string0 = stopWatch1.toString();
      stopWatch1.start();
      stopWatch1.reset();
      stopWatch1.start();
      stopWatch1.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test28739()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      long long0 = stopWatch0.getTime();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop_original();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.suspend();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33431()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test31400()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop_original();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch1.suspend();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test14()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.reset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2419()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test31063()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30882()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29649()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch0.suspend();
      stopWatch1.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test29255()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      StopWatch stopWatch2 = new StopWatch();
      String string0 = stopWatch2.toString();
      stopWatch2.reset();
      stopWatch1.start();
      StopWatch stopWatch3 = new StopWatch();
      long long0 = stopWatch2.getTime();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch3.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test30059()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch0.suspend();
      stopWatch1.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test31225()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2279()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      String string0 = stopWatch0.toString();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test54()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test22_dup1()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      String string0 = stopWatch0.toString();
      stopWatch0.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test12_dup1()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.reset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7610()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34763()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33655()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      String string0 = stopWatch0.toString();
      stopWatch0.reset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test27855()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      StopWatch stopWatch1 = new StopWatch();
      String string0 = stopWatch1.toString();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32735()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34471()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch0.suspend();
      stopWatch1.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test26()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.reset();
      String string0 = stopWatch0.toString();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1198()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34889()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      StopWatch stopWatch2 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32019()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33577()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      StopWatch stopWatch2 = new StopWatch();
      stopWatch1.stop();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test34265()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.suspend();
      stopWatch0.stop();
      StopWatch stopWatch1 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5803()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.split();
      stopWatch0.split();
      long long0 = stopWatch0.getTime();
      stopWatch0.suspend();
      StopWatch stopWatch1 = new StopWatch();
      long long1 = stopWatch0.getTime();
      stopWatch0.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test1415()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.split();
      stopWatch0.split();
      String string0 = stopWatch0.toSplitString();
      long long0 = stopWatch0.getTime();
      stopWatch0.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test64()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36785()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      StopWatch stopWatch2 = new StopWatch();
      String string0 = stopWatch2.toString();
      stopWatch0.stop();
      stopWatch1.reset();
      stopWatch2.reset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36740()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.reset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test35426_dup1()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      String string0 = stopWatch1.toString();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33736()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch1.start();
      stopWatch0.start();
      stopWatch0.stop();
      stopWatch1.suspend();
      StopWatch stopWatch2 = new StopWatch();
      stopWatch1.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch2.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32844()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      StopWatch stopWatch1 = new StopWatch();
      stopWatch0.start();
      stopWatch1.start();
      stopWatch0.stop();
      stopWatch1.suspend();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test36448()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      StopWatch stopWatch1 = new StopWatch();
      String string0 = stopWatch1.toString();
      stopWatch0.stop();
      stopWatch1.reset();
      stopWatch1.reset();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch1.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test32507()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test8_dup1()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33481()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop();
      StopWatch stopWatch1 = new StopWatch();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test33458()  throws Throwable  {
    try {
      StopWatch stopWatch0 = new StopWatch();
      stopWatch0.start();
      stopWatch0.stop_original();
      // Undeclared exception: org.evosuite.runtime.mock.java.lang.MockIllegalStateException
      // Stopwatch is not running. 
      stopWatch0.stop();
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}