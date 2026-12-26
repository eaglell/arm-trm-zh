##### ​C6.2.291 MSR
(register)

##### C6.2.291 MSR (register)

Move general-purpose register to System register

This instruction allows the PE to write an AArch64 System register from a general-purpose register.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b0e?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b0e" />

</div>

###### Encoding

<div>

    MSR  (<systemreg>|S<op0>_<op1>_<Cn>_<Cm>_<op2>), <Xt>

</div>

###### Decode for this encoding

<div>

    let t : integer       = UInt(Rt);
    let sys_op0 : bits(2) = ‘1’ :: o0;
    let sys_op1 : bits(3) = op1;
    let sys_op2 : bits(3) = op2;
    let sys_crn : bits(4) = CRn;
    let sys_crm : bits(4) = CRm;

</div>

###### Assembler Symbols

\<systemreg\>  
<a href="" id="isa_msr_reg_mrs_values">​</a>

Is a System register name, encoded in “o0:op1:CRn:CRm:op2”.

The System register names are defined in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions?lang=en#autogen_registers_aarch64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions?lang=en#autogen_registers_aarch64">AArch64 System Register Descriptions</a>.

<!-- -->

\<op0\>  
<a href="" id="isa_msr_reg_op0_option">​</a>

Is an unsigned immediate, encoded in “o0”:

| **o0** | **\<op0\>** |
|--------|-------------|
| `0`    | `2`         |
| `1`    | `3`         |

<!-- -->

\<op1\>  
<a href="" id="isa_msr_reg_op1">​</a>

Is a 3-bit unsigned immediate, in the range 0 to 7, encoded in the “op1” field.

<!-- -->

\<Cn\>  
<a href="" id="isa_msr_reg_cn">​</a>

Is a name ‘Cn’, with ‘n’ in the range 0 to 15, encoded in the “CRn” field.

<!-- -->

\<Cm\>  
<a href="" id="isa_msr_reg_cm">​</a>

Is a name ‘Cm’, with ‘m’ in the range 0 to 15, encoded in the “CRm” field.

<!-- -->

\<op2\>  
<a href="" id="isa_msr_reg_op2">​</a>

Is a 3-bit unsigned immediate, in the range 0 to 7, encoded in the “op2” field.

<!-- -->

\<Xt\>  
<a href="" id="isa_msr_reg_xtorxzr__3">​</a>

Is the 64-bit name of the general-purpose source register, encoded in the “Rt” field.

###### Operation

<div>

    AArch64_SysRegWrite(sys_op0, sys_op1, sys_crn, sys_crm, sys_op2, t);

</div>
