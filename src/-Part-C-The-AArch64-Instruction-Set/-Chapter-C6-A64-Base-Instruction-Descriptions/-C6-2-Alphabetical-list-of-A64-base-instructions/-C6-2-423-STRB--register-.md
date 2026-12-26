##### ​C6.2.423 STRB
(register)

##### C6.2.423 STRB (register)

Store register byte (register)

This instruction calculates an address from a base register value and an offset register value, and stores a byte from a 32-bit register to the calculated address. For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

The instruction uses an offset addressing mode, that calculates the address used for the memory access from a base register value and an offset register value. The offset can be optionally shifted and extended.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac8f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac8f" />

</div>

###### Encoding for the Extended register variant

Applies when `(option != '011')`

<div>

    STRB  <Wt>, [<Xn|SP>, (<Wm>|<Xm>), <extend> {<amount>}]

</div>

###### Encoding for the Shifted register variant

Applies when `(option == '011')`

<div>

    STRB  <Wt>, [<Xn|SP>, <Xm>{, LSL <amount>}]

</div>

###### Decode for all variants of this encoding

<div>

    if option[1] == ‘0’ then EndOfDecode(Decode_UNDEF); end;         // sub-word index
    let extend_type : ExtendType = DecodeRegExtend(option);
    let shift : integer{} = 0;

</div>

###### Assembler Symbols

\<Wt\>  
<a href="" id="isa_strb_reg_wtorwzr__4">​</a>

Is the 32-bit name of the general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_strb_reg_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Wm\>  
<a href="" id="isa_strb_reg_wmorwzr">​</a>

When `option<0>` is set to 0, is the 32-bit name of the general-purpose index register, encoded in the “Rm” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_strb_reg_xmorxzr__2">​</a>

When `option<0>` is set to 1, is the 64-bit name of the general-purpose index register, encoded in the “Rm” field.

<!-- -->

\<extend\>  
<a href="" id="isa_strb_reg_extend_option">​</a>

Is the index extend specifier, encoded in “option”:

| **option** | **\<extend\>** |
|------------|----------------|
| `010`      | `UXTW`         |
| `110`      | `SXTW`         |
| `111`      | `SXTX`         |

<!-- -->

\<amount\>  
<a href="" id="isa_strb_reg_amount">​</a>

Is the index shift amount, it must be `#0`, encoded in “S” as 0 if omitted, or as 1 if present.

###### Shared Decode

<div>

    let t : integer{} = UInt(Rt);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let nontemporal : boolean = FALSE;
    let tagchecked : boolean = TRUE;

</div>

###### Operation

<div>

    let offset : bits(64) = ExtendReg{64}(m, extend_type, shift);
    var address : bits(64);
    let privileged : boolean = PSTATE.EL != EL0;
    let accdesc : AccessDescriptor = CreateAccDescGPR(MemOp_STORE, nontemporal, privileged,
                                                      tagchecked, t);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    address = AddressAdd(address, offset, accdesc);
    Mem{8}(address, accdesc) = X{8}(t);

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
