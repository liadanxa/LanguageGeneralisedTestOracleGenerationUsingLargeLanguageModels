// Generated — merged test snippets
// Intended for reading; may require scaffolding to compile.


import org.junit.Test;
import java.lang.System;
import java.lang.reflect.Array;
import java.util.Collection;
import java.util.Comparator;
import java.util.Iterator;
import java.util.LinkedList;
import java.util.List;
import java.util.ListIterator;
import java.util.Spliterator;
import java.util.function.Consumer;
import java.util.function.Function;
import java.util.function.Predicate;
import java.util.function.UnaryOperator;
import java.util.stream.Stream;
import org.apache.commons.lang.ClassUtils;
import org.evosuite.runtime.EvoRunner;
import org.evosuite.runtime.EvoRunnerParameters;
import org.junit.After;
import org.junit.Before;
import org.junit.runner.RunWith;

import static org.evosuite.runtime.EvoAssertions.*;
import static org.junit.Assert.*;

public class FailingTests {

public void test46_dup2()  throws Throwable  {
    try {
      String string0 = ">;>cd&,+%\\N[//Iy";
      String string1 = ClassUtils.getShortClassName(">;>cd&,+%N[//Iy");
      String string2 = ClassUtils.getPackageName((Object) ">;>cd&,+%N[//Iy", ">;>cd&,+%N[//Iy");
      String string3 = "";
      String string4 = ClassUtils.getPackageCanonicalName((Object) ">;>cd&,+%N[//Iy", "");
      ClassUtils classUtils0 = new ClassUtils();
      String string5 = ClassUtils.getShortCanonicalName("");
      ClassLoader classLoader0 = ClassLoader.getSystemClassLoader();
      ClassLoader classLoader1 = classLoader0.getParent();
      classLoader0.setClassAssertionStatus("i", true);
      classLoader1.setDefaultAssertionStatus(false);
      ClassLoader classLoader2 = ClassLoader.getSystemClassLoader();
      classLoader1.setClassAssertionStatus(">;>cd&,+%N[//Iy", false);
      classLoader0.setClassAssertionStatus("$", true);
      // Declared exception: java.lang.ClassNotFoundException
      // Ivp!d=DY-a&5
      ClassUtils.getClass(classLoader1, "Ivp!d=DY-a&5");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test4693()  throws Throwable  {
    try {
      Object object0 = new Object();
      String string0 = "\")HM7uw";
      String string1 = ClassUtils.getShortClassName(object0, "\")HM7uw");
      String string2 = ClassUtils.getShortClassName("<p/$` ");
      String string3 = ClassUtils.getPackageCanonicalName("`1/*594v9s");
      String string4 = ClassUtils.getShortClassName("<p/.` ");
      String string5 = ClassUtils.getPackageCanonicalName("4.9");
      ClassLoader classLoader0 = ClassLoader.getSystemClassLoader();
      // Declared exception: java.lang.ClassNotFoundException
      // 1.6
      ClassUtils.getClass(classLoader0, "1.6", true);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test5584()  throws Throwable  {
    try {
      Object object0 = new Object();
      String string0 = ClassUtils.getShortClassName(object0, "~A~h1");
      String string1 = ClassUtils.getShortClassName_orig("<p/$` ", "Object");
      String string2 = ClassUtils.getPackageCanonicalName("`1/*594v9s");
      String string3 = ClassUtils.getShortClassName("String");
      String string4 = ClassUtils.getPackageName(object0, "String");
      Class<Object> class0 = Object.class;
      // Declared exception: java.lang.NoSuchMethodException
      // java.lang.Object.4()
      ClassUtils.getPublicMethod(class0, "4", (Class<?>[]) null);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test2991()  throws Throwable  {
    try {
      Object[] objectArray0 = new Object[4];
      Object object0 = new Object();
      objectArray0[0] = object0;
      Object object1 = new Object();
      objectArray0[1] = object1;
      Object object2 = new Object();
      objectArray0[2] = object2;
      Object object3 = new Object();
      objectArray0[3] = object3;
      Class<?>[] classArray0 = ClassUtils.toClass(objectArray0);
      String string0 = ClassUtils.getShortCanonicalName("'KS1jUp9k//KO-ZX");
      String string1 = ClassUtils.getShortClassName("zw0P%^%m~aeV%`)$");
      String string2 = ClassUtils.getShortClassName((Object) "'KS1jUp9k//KO-ZX", "(u|Thj\"k>");
      String string3 = ClassUtils.getPackageCanonicalName(object2, "'KS1jUp9k//KO-ZX");
      Class<Object> class0 = Object.class;
      Class<?> class1 = ClassUtils.primitiveToWrapper(class0);
      List<Class<?>> list0 = ClassUtils.getAllInterfaces(class0);
      boolean boolean0 = ClassUtils.isAssignable(classArray0, classArray0);
      Class<?> class2 = ClassUtils.primitiveToWrapper(class1);
      ClassLoader classLoader0 = ClassLoader.getSystemClassLoader();
      ClassLoader classLoader1 = classLoader0.getParent();
      classLoader1.setClassAssertionStatus("java.lang", true);
      // Declared exception: java.lang.ClassNotFoundException
      // zw0P%^%m~aeV%`)$
      ClassUtils.getClass(classLoader0, "zw0P%^%m~aeV%`)$", false);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test7120()  throws Throwable  {
    try {
      Class<Object> class0 = Object.class;
      String string0 = ClassUtils.getShortClassName_orig("J5/*YdZ", "J5/*YdZ");
      ClassLoader classLoader0 = ClassLoader.getSystemClassLoader();
      ClassLoader classLoader1 = ClassLoader.getSystemClassLoader();
      Class<Object>[] classArray0 = (Class<Object>[]) Array.newInstance(Class.class, 5);
      classArray0[0] = class0;
      classArray0[1] = class0;
      classArray0[2] = class0;
      classArray0[3] = class0;
      classArray0[4] = class0;
      Class<?>[] classArray1 = ClassUtils.primitivesToWrappers(classArray0);
      String string1 = ClassUtils.getShortClassName(class0);
      String string2 = ClassUtils.getPackageName("J5/*YdZ");
      Object object0 = new Object();
      String string3 = ClassUtils.getShortClassName(object0, "t");
      String string4 = ClassUtils.getShortCanonicalName((Object) class0, "Object");
      String string5 = ClassUtils.getShortClassName("");
      String string6 = ClassUtils.getShortClassName(class0);
      classLoader0.setClassAssertionStatus("Object", false);
      classLoader0.setClassAssertionStatus("[java.lang.String", false);
      Boolean boolean0 = new Boolean("J5/*YdZ");
      String string7 = ClassUtils.getPackageName((Object) class0, (String) null);
      ClassUtils classUtils0 = new ClassUtils();
      String string8 = ClassUtils.getShortCanonicalName((String) null);
      // Declared exception: java.lang.ClassNotFoundException
      // Class 'n9'.class' should be in target project, but could not be found!
      ClassUtils.getClass("n9'", false);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

public void test882()  throws Throwable  {
    try {
      String string0 = ClassUtils.getPackageCanonicalName("EP-=E.ZbUS/2");
      String string1 = ClassUtils.getShortClassName((Object) "EP-=E.ZbUS/2", "EP-=E");
      Class<Object> class0 = Object.class;
      String string2 = ClassUtils.getShortClassName(class0);
      ClassLoader classLoader0 = ClassLoader.getSystemClassLoader();
      ClassLoader classLoader1 = classLoader0.getParent();
      Class<String> class1 = String.class;
      boolean boolean0 = ClassUtils.isAssignable(class1, class0, false);
      String string3 = ClassUtils.getShortClassName((Object) classLoader0, "Can't find a public method for ");
      Class<String>[] classArray0 = (Class<String>[]) Array.newInstance(Class.class, 5);
      Class<String> class2 = String.class;
      classArray0[0] = class2;
      classArray0[1] = class1;
      classArray0[2] = class1;
      classArray0[3] = class1;
      classArray0[4] = class1;
      boolean boolean1 = ClassUtils.isAssignable(classArray0, classArray0, false);
      List<Class<?>> list0 = ClassUtils.getAllInterfaces(class1);
      ClassLoader classLoader2 = ClassLoader.getSystemClassLoader();
      ClassLoader classLoader3 = classLoader0.getParent();
      ClassLoader classLoader4 = classLoader3.getParent();
      ClassLoader classLoader5 = classLoader3.getParent();
      // Declared exception: java.lang.ClassNotFoundException
      // Class '~A(~i6iyM8Qs{Hnnd.class' should be in target project, but could not be found!
      ClassUtils.getClass("~A(~i6iyM8Qs{Hnnd");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test76()  throws Throwable  {
    try {
      ClassUtils classUtils0 = new ClassUtils();
      String string0 = ClassUtils.getPackageCanonicalName("$");
      Object object0 = new Object();
      String string1 = ClassUtils.getPackageCanonicalName(object0, ".");
      Class<Object> class0 = Object.class;
      Class<ClassUtils> class1 = ClassUtils.class;
      boolean boolean0 = ClassUtils.isAssignable(class0, class1);
      Class<Object> class2 = Object.class;
      Class<?> class3 = ClassUtils.wrapperToPrimitive(class2);
      Class<Object> class4 = Object.class;
      String string2 = ClassUtils.getPackageName((Object) class4, "6H}s(hmzQ");
      Class<ClassUtils>[] classArray0 = (Class<ClassUtils>[]) Array.newInstance(Class.class, 7);
      classArray0[0] = class1;
      classArray0[1] = class1;
      classArray0[2] = class1;
      classArray0[3] = class1;
      classArray0[4] = class1;
      classArray0[5] = class1;
      Class<ClassUtils> class5 = ClassUtils.class;
      classArray0[6] = class5;
      // Declared exception: java.lang.NoSuchMethodException
      // java.lang.Object.1DobK(Bg.(org.apache.commons.lang.ClassUtils, org.apache.commons.lang.ClassUtils, org.apache.commons.lang.ClassUtils, org.apache.commons.lang.ClassUtils, org.apache.commons.lang.ClassUtils, org.apache.commons.lang.ClassUtils, org.apache.commons.lang.ClassUtils)
      ClassUtils.getPublicMethod(class4, "1DobK(Bg.", classArray0);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test28()  throws Throwable  {
    try {
      String string0 = ClassUtils.getShortCanonicalName((String) null);
      Class<Object> class0 = Object.class;
      boolean boolean0 = ClassUtils.isInnerClass(class0);
      String string1 = ClassUtils.getPackageName(class0);
      Class<ClassUtils> class1 = ClassUtils.class;
      boolean boolean1 = ClassUtils.isAssignable(class0, class1, false);
      String string2 = ClassUtils.getShortClassName((Object) class1, "");
      ClassUtils classUtils0 = new ClassUtils();
      ClassLoader classLoader0 = ClassLoader.getSystemClassLoader();
      ClassLoader classLoader1 = classLoader0.getParent();
      ClassLoader classLoader2 = classLoader0.getParent();
      // Declared exception: java.lang.ClassNotFoundException
      // Class 'Class.class' should be in target project, but could not be found!
      ClassUtils.getClass("Class");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test16()  throws Throwable  {
    try {
      Class<ClassUtils> class0 = ClassUtils.class;
      boolean boolean0 = ClassUtils.isInnerClass(class0);
      String string0 = ClassUtils.getPackageName("DD|J|GO#3Va`/*[EeL");
      Object object0 = new Object();
      String string1 = ClassUtils.getShortClassName(object0, "");
      Class<ClassUtils> class1 = ClassUtils.class;
      String string2 = ClassUtils.getShortClassName(class1);
      ClassLoader classLoader0 = ClassLoader.getSystemClassLoader();
      ClassLoader classLoader1 = classLoader0.getParent();
      // Declared exception: java.lang.ClassNotFoundException
      // 
      ClassUtils.getClass(classLoader1, "", false);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test10()  throws Throwable  {
    try {
      String string0 = ClassUtils.getShortCanonicalName((Object) null, "");
      ClassUtils classUtils0 = new ClassUtils();
      Class<ClassUtils>[] classArray0 = (Class<ClassUtils>[]) Array.newInstance(Class.class, 0);
      boolean boolean0 = ClassUtils.isAssignable(classArray0, classArray0, true);
      String string1 = ClassUtils.getShortClassName_orig("", ".");
      boolean boolean1 = ClassUtils.isAssignable(classArray0, classArray0, true);
      boolean boolean2 = ClassUtils.isAssignable(classArray0, classArray0, true);
      String string2 = ClassUtils.getPackageCanonicalName((Object) classUtils0, "");
      ClassLoader classLoader0 = ClassLoader.getSystemClassLoader();
      ClassLoader classLoader1 = classLoader0.getParent();
      // Declared exception: java.lang.ClassNotFoundException
      // String
      ClassUtils.getClass(classLoader1, "String", true);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test8()  throws Throwable  {
    try {
      Class<ClassUtils> class0 = ClassUtils.class;
      String string0 = ClassUtils.getPackageName(class0);
      String string1 = ClassUtils.getShortCanonicalName("");
      ClassUtils classUtils0 = new ClassUtils();
      Class<ClassUtils> class1 = ClassUtils.class;
      String string2 = ClassUtils.getPackageCanonicalName("$");
      ClassLoader classLoader0 = ClassLoader.getSystemClassLoader();
      // Declared exception: java.lang.ClassNotFoundException
      // org.apache.commons.lang
      ClassUtils.getClass(classLoader0, "org.apache.commons.lang", false);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

  @Test(timeout = 4000)
  public void test6()  throws Throwable  {
    try {
      String string0 = ClassUtils.getPackageCanonicalName("'; the SystemUtils property value will default to null.");
      Class<Object> class0 = Object.class;
      String string1 = ClassUtils.getShortCanonicalName(class0);
      ClassLoader classLoader0 = ClassLoader.getSystemClassLoader();
      ClassLoader classLoader1 = classLoader0.getParent();
      classLoader1.clearAssertionStatus();
      classLoader1.setClassAssertionStatus("Object", true);
      // Declared exception: java.lang.ClassNotFoundException
      // defects4j.instrumentation.enabled
      ClassUtils.getClass(classLoader1, "defects4j.instrumentation.enabled");
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }
}

public void test16_dup1()  throws Throwable  {
    try {
      Class<ClassUtils> class0 = ClassUtils.class;
      boolean boolean0 = ClassUtils.isInnerClass(class0);
      String string0 = ClassUtils.getPackageName("DD|J|GO#3Va`/*[EeL");
      Object object0 = new Object();
      String string1 = ClassUtils.getShortClassName(object0, "");
      Class<ClassUtils> class1 = ClassUtils.class;
      String string2 = ClassUtils.getShortClassName(class1);
      ClassLoader classLoader0 = ClassLoader.getSystemClassLoader();
      ClassLoader classLoader1 = classLoader0.getParent();
      // Declared exception: java.lang.ClassNotFoundException
      // 
      ClassUtils.getClass(classLoader1, "", false);
    } catch(Throwable t) {
      verifyOracleException(t);
    }
  }

}