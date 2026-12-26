##### ​A1.4.4 Single-precision floating-point
format

##### A1.4.4 Single-precision floating-point format

The single-precision floating-point format is as defined by the IEEE 754 standard.

This description includes Arm-specific details that are left open by the standard. It is only intended as an introduction to the formats and to the values they can contain. For full details, especially of the handling of infinities, NaNs, and signed zeros, see the IEEE 754 standard.

A single-precision value is a 32-bit word with the format:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a30b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a30b" />

</div>

The interpretation of the format depends on the value of the exponent field, bits\[30:23\]:

0 \< exponent \< `0xFF`  
The value is a normalized number and is equal to:

(-1)<sup>S</sup> × 2<sup>(exponent - 127)</sup> × (1.fraction)

The minimum positive normalized number is 2<sup>-126</sup>, or approximately 1.175 × 10<sup>-38</sup>.

The maximum positive normalized number is (2 - 2<sup>-23</sup>) × 2<sup>127</sup>, or approximately 3.403 × 10<sup>38</sup>.

exponent == 0  
The value is either a zero or a denormalized number, depending on the fraction bits:

fraction == 0  
The value is a zero. There are two distinct zeros:

+0  
When S==0.

-0  
When S==1.

These usually behave identically. In particular, the result is *equal* if +0 and -0 are compared as floating-point numbers. However, they yield different results in some circumstances. For example, the sign of the infinity produced as the result of dividing by zero depends on the sign of the zero. The two zeros can be distinguished from each other by performing an integer comparison of the two words.

fraction != 0  
The value is a denormalized number and is equal to:

(-1)<sup>S</sup> × 2<sup>-126</sup> × (0.fraction)

The minimum positive denormalized number is 2<sup>-149</sup>, or approximately 1.401 × 10<sup>-45</sup>.

Denormalized numbers are always flushed to zero in Advanced SIMD processing in AArch32 state. They are optionally flushed to zero in floating-point processing and in Advanced SIMD processing in AArch64 state. For details, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-6-Flushing-denormalized-numbers-to-zero?lang=en#chdbdeij">Flushing denormalized numbers to zero</a>.

exponent == `0xFF`  
The value is either an *infinity* or a *Not a Number* (NaN), depending on the fraction bits:

fraction == 0  
The value is an infinity. There are two distinct infinities:

+infinity  
When S==0. This represents all positive numbers that are too big to be represented accurately as a normalized number.

-infinity  
When S==1. This represents all negative numbers with an absolute value that is too big to be represented accurately as a normalized number.

fraction != 0  
The value is a NaN, and is either a *quiet NaN* or a *signaling NaN*.

The two types of NaN are distinguished by their most significant fraction bit, bit\[22\]:

bit\[22\] == 0  
The NaN is a signaling NaN. The sign bit can take any value, and the remaining fraction bits can take any value except all zeros.

bit\[22\] == 1  
The NaN is a quiet NaN. The sign bit and remaining fraction bits can take any value.

For details of the *default NaN*, see <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-7-NaN-handling-and-the-default-NaN?lang=en#babjcbbc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-5-Floating-point-support/-A1-5-7-NaN-handling-and-the-default-NaN?lang=en#babjcbbc">Default NaN</a>.

> #### Note
>
> NaNs with different sign or fraction bits are distinct NaNs, but this does not mean software can use floating-point comparison instructions to distinguish them. This is because the IEEE 754 standard specifies that a NaN compares as *unordered* with everything, including itself.
