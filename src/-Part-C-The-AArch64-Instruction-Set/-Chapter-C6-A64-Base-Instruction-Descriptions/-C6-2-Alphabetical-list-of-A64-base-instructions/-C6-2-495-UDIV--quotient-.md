##### ​C6.2.495 UDIV (quotient)

##### C6.2.495 UDIV (quotient)

Unsigned divide

This instruction divides the first unsigned source register value by the second unsigned source register value, and writes the result to the destination register. Dividing by zero writes the value zero to the destination register. The condition flags are not affected.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b34d?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b34d" />

</div>

###### Encoding for the 32-bit variant

Applies when `(sf == '0')`

<div>

    UDIV  <Wd>, <Wn>, <Wm>

</div>

###### Encoding for the 64-bit variant

Applies when `(sf == '1')`

<div>

    UDIV  <Xd>, <Xn>, <Xm>

</div>

###### Decode for all variants of this encoding

<div>

    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let datasize : integer{} = 32 << UInt(sf);

</div>

###### Assembler Symbols

\<Wd\>  
<a href="" id="isa_udiv_wdorwzr">​</a>

Is the 32-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Wn\>  
<a href="" id="isa_udiv_wnorwzr__3">​</a>

Is the 32-bit name of the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Wm\>  
<a href="" id="isa_udiv_wmorwzr__2">​</a>

Is the 32-bit name of the second general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<Xd\>  
<a href="" id="isa_udiv_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_udiv_xnorxzr__12">​</a>

Is the 64-bit name of the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_udiv_xmorxzr__4">​</a>

Is the 64-bit name of the second general-purpose source register, encoded in the “Rm” field.

###### Operation

<div>

    let operand1 : bits(datasize) = X{datasize}(n);
    let operand2 : bits(datasize) = X{datasize}(m);
    let dividend : integer = UInt(operand1);
    let divisor : integer = UInt(operand2);
    var result : integer;
    if divisor == 0 then
        result = 0;
    else
        result = dividend DIVRM divisor;
    end;
    X{datasize}(d) = result[datasize-1:0];

</div>
