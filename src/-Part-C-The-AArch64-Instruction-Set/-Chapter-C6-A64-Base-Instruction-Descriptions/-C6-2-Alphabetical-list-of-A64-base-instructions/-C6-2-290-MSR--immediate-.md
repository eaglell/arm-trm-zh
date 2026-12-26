##### ​C6.2.290 MSR
(immediate)

##### C6.2.290 MSR (immediate)

Move immediate value to special register

This instruction moves an immediate value to selected bits of the PSTATE. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">Process state, PSTATE</a>.

The bits that can be written by this instruction are:

- PSTATE.D, PSTATE.A, PSTATE.I, PSTATE.F, and PSTATE.SP.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_ssbs" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_ssbs">FEAT_SSBS</a> is implemented, PSTATE.SSBS.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_pan" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_pan">FEAT_PAN</a> is implemented, PSTATE.PAN.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_uao" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_uao">FEAT_UAO</a> is implemented, PSTATE.UAO.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_dit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_dit">FEAT_DIT</a> is implemented, PSTATE.DIT.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte">FEAT_MTE</a> is implemented, PSTATE.TCO.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_nmi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_nmi">FEAT_NMI</a> is implemented, PSTATE.ALLINT.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_sme">FEAT_SME</a> is implemented, PSTATE.SM and PSTATE.ZA.
- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_ebep" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_ebep">FEAT_EBEP</a>, <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_spe_exc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_spe_exc">FEAT_SPE_EXC</a>, or <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_trbe_exc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-7-The-Armv9-6-architecture-extension?lang=en#feat_feat_trbe_exc">FEAT_TRBE_EXC</a> is implemented, PSTATE.PM.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte">FEAT_MTE</a> is implemented and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a> is not implemented, it is <span class="small">IMPLEMENTATION DEFINED</span> whether writes to PSTATE.TCO by this instruction are ignored.

This instruction is used by the aliases <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-379-SMSTART?lang=en#isa_smstart_msr_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-379-SMSTART?lang=en#isa_smstart_msr_imm">SMSTART</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-380-SMSTOP?lang=en#isa_smstop_msr_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-380-SMSTOP?lang=en#isa_smstop_msr_imm">SMSTOP</a>.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8afc3?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8afc3" />

</div>

###### Encoding

Applies when `(!(op1 == '000' && op2 IN {'00x', '010'}))`

<div>

    MSR  <pstatefield>, #<imm>

</div>

###### Decode for this encoding

<div>

    if op1 == ‘000’ && op2 == ‘000’ then See(“CFINV”); end;
    if op1 == ‘000’ && op2 == ‘001’ then See(“XAFLAG”); end;
    if op1 == ‘000’ && op2 == ‘010’ then See(“AXFLAG”); end;
    var min_EL : bits(2);
    var need_secure : boolean = FALSE;
    case op1 of
        when ‘00x’ =>
            min_EL = EL1;
        when ‘010’ =>
            min_EL = EL1;
        when ‘011’ =>
            min_EL = EL0;
        when ‘100’ =>
            min_EL = EL2;
        when ‘101’ =>
            if !IsFeatureImplemented(FEAT_VHE) then EndOfDecode(Decode_UNDEF); end;
            min_EL = EL2;
        when ‘110’ =>
            min_EL = EL3;
        when ‘111’ =>
            min_EL = EL1;
            need_secure = TRUE;
    end;
    let operand : bits(4) = CRm;
    var field : PSTATEField;
    case op1::op2 of
        when ‘000 011’ =>
            if !IsFeatureImplemented(FEAT_UAO) then EndOfDecode(Decode_UNDEF); end;
            field = PSTATEField_UAO;
        when ‘000 100’ =>
            if !IsFeatureImplemented(FEAT_PAN) then EndOfDecode(Decode_UNDEF); end;
            field = PSTATEField_PAN;
        when ‘000 101’ => field = PSTATEField_SP;
        when ‘001 000’ =>
            case CRm of
                when ‘000x’ =>
                    if !IsFeatureImplemented(FEAT_NMI) then EndOfDecode(Decode_UNDEF); end;
                    field = PSTATEField_ALLINT;
                when ‘001x’ =>
                    if (!IsFeatureImplemented(FEAT_EBEP) &&
                          !IsFeatureImplemented(FEAT_SPE_EXC) &&
                          !IsFeatureImplemented(FEAT_TRBE_EXC)) then EndOfDecode(Decode_UNDEF); end;
                    field = PSTATEField_PM;
                otherwise =>
                    EndOfDecode(Decode_UNDEF);
            end;
        when ‘011 010’ =>
            if !IsFeatureImplemented(FEAT_DIT) then EndOfDecode(Decode_UNDEF); end;
            field = PSTATEField_DIT;
        when ‘011 011’ =>
            case CRm of
                when ‘001x’ =>
                    if !IsFeatureImplemented(FEAT_SME) then EndOfDecode(Decode_UNDEF); end;
                    field = PSTATEField_SVCRSM;
                when ‘010x’ =>
                    if !IsFeatureImplemented(FEAT_SME) then EndOfDecode(Decode_UNDEF); end;
                    field = PSTATEField_SVCRZA;
                when ‘011x’ =>
                    if !IsFeatureImplemented(FEAT_SME) then EndOfDecode(Decode_UNDEF); end;
                    field = PSTATEField_SVCRSMZA;
                otherwise =>
                    EndOfDecode(Decode_UNDEF);
            end;
        when ‘011 100’ =>
            if !IsFeatureImplemented(FEAT_MTE) then EndOfDecode(Decode_UNDEF); end;
            field = PSTATEField_TCO;
        when ‘011 110’ => field = PSTATEField_DAIFSet;
        when ‘011 111’ => field = PSTATEField_DAIFClr;
        when ‘011 001’ =>
            if !IsFeatureImplemented(FEAT_SSBS) then EndOfDecode(Decode_UNDEF); end;
            field = PSTATEField_SSBS;
        otherwise =>      EndOfDecode(Decode_UNDEF);
    end;

</div>

###### Assembler Symbols

\<pstatefield\>  
<a href="" id="isa_msr_imm_pstatefield_option">​</a>

Is a PSTATE field name. For the MSR instruction, this is encoded in “CRm:op1:op2”:

| **CRm** | **op1** | **op2** | **\<pstatefield\>** | **Architectural Feature**                    |
|---------|---------|---------|---------------------|----------------------------------------------|
| `000x`  | `001`   | `000`   | `ALLINT`            | `FEAT_NMI`                                   |
| `000x`  | `011`   | `011`   | `RESERVED`          | `-`                                          |
| `001x`  | `001`   | `000`   | `PM`                | `FEAT_EBEP || FEAT_SPE_EXC || FEAT_TRBE_EXC` |
| `001x`  | `011`   | `011`   | `SVCRSM`            | `FEAT_SME`                                   |
| `010x`  | `011`   | `011`   | `SVCRZA`            | `FEAT_SME`                                   |
| `01xx`  | `001`   | `000`   | `RESERVED`          | `-`                                          |
| `011x`  | `011`   | `011`   | `SVCRSMZA`          | `FEAT_SME`                                   |
| `xxxx`  | `000`   | `011`   | `UAO`               | `FEAT_UAO`                                   |
| `xxxx`  | `000`   | `100`   | `PAN`               | `FEAT_PAN`                                   |
| `xxxx`  | `000`   | `101`   | `SPSel`             | `-`                                          |
| `xxxx`  | `000`   | `11x`   | `RESERVED`          | `-`                                          |
| `xxxx`  | `001`   | `001`   | `RESERVED`          | `-`                                          |
| `xxxx`  | `001`   | `01x`   | `RESERVED`          | `-`                                          |
| `xxxx`  | `001`   | `1xx`   | `RESERVED`          | `-`                                          |
| `xxxx`  | `010`   | `xxx`   | `RESERVED`          | `-`                                          |
| `xxxx`  | `011`   | `000`   | `RESERVED`          | `-`                                          |
| `xxxx`  | `011`   | `001`   | `SSBS`              | `FEAT_SSBS`                                  |
| `xxxx`  | `011`   | `010`   | `DIT`               | `FEAT_DIT`                                   |
| `xxxx`  | `011`   | `100`   | `TCO`               | `FEAT_MTE`                                   |
| `xxxx`  | `011`   | `101`   | `RESERVED`          | `-`                                          |
| `xxxx`  | `011`   | `110`   | `DAIFSet`           | `-`                                          |
| `xxxx`  | `011`   | `111`   | `DAIFClr`           | `-`                                          |
| `xxxx`  | `1xx`   | `xxx`   | `RESERVED`          | `-`                                          |
| `1xxx`  | `001`   | `000`   | `RESERVED`          | `-`                                          |
| `1xxx`  | `011`   | `011`   | `RESERVED`          | `-`                                          |

For the SMSTART and SMSTOP aliases, this is encoded in “CRm\<2:1\>”, where `'01'` specifies SVCRSM, `'10'` specifies SVCRZA, and `'11'` specifies SVCRSMZA.

<!-- -->

\<imm\>  
<a href="" id="isa_msr_imm_msr_imm">​</a>

Is a 4-bit unsigned immediate, in the range 0 to 15, encoded in the “CRm” field. Restricted to the range 0 to 1, encoded in “CRm\<0\>”, when \<pstatefield\> is ALLINT, PM, SVCRSM, SVCRSMZA, or SVCRZA.

###### Alias Conditions

| **Alias** | **Is preferred when**                           |
|-----------|-------------------------------------------------|
| `SMSTART` | `op1 == '011' && CRm == '0xx1' && op2 == '011'` |
| `SMSTOP`  | `op1 == '011' && CRm == '0xx0' && op2 == '011'` |

###### Operation

<div>

    if UInt(PSTATE.EL) < UInt(min_EL) then Undefined(); end;
    if need_secure && CurrentSecurityState() != SS_Secure then Undefined(); end;
    case field of
        when PSTATEField_SSBS =>
            PSTATE.SSBS = operand[0];
        when PSTATEField_SP =>
            PSTATE.SP = operand[0];
        when PSTATEField_DAIFSet =>
            AArch64_CheckDAIFAccess(PSTATEField_DAIFSet);
            PSTATE.D = PSTATE.D OR operand[3];
            PSTATE.A = PSTATE.A OR operand[2];
            PSTATE.I = PSTATE.I OR operand[1];
            PSTATE.F = PSTATE.F OR operand[0];
        when PSTATEField_DAIFClr =>
            AArch64_CheckDAIFAccess(PSTATEField_DAIFClr);
            PSTATE.D = PSTATE.D AND NOT operand[3];
            PSTATE.A = PSTATE.A AND NOT operand[2];
            PSTATE.I = PSTATE.I AND NOT operand[1];
            PSTATE.F = PSTATE.F AND NOT operand[0];
        when PSTATEField_PAN =>
            PSTATE.PAN = operand[0];
        when PSTATEField_UAO =>
            PSTATE.UAO = operand[0];
        when PSTATEField_DIT =>
            PSTATE.DIT = operand[0];
        when PSTATEField_TCO =>
            PSTATE.TCO = operand[0];
        when PSTATEField_ALLINT =>
            if (PSTATE.EL == EL1 && IsHCRXEL2Enabled() &&
                  HCRX_EL2().TALLINT == ‘1’ && operand[0] == ‘1’) then
                AArch64_SystemAccessTrap(EL2, 0x18);
            end;
            PSTATE.ALLINT = operand[0];
        when PSTATEField_SVCRSM =>
            CheckSMEAccess();
            SetPSTATE_SM(operand[0]);
        when PSTATEField_SVCRZA =>
            CheckSMEAccess();
            SetPSTATE_ZA(operand[0]);
        when PSTATEField_SVCRSMZA =>
            CheckSMEAccess();
            SetPSTATE_SM(operand[0]);
            SetPSTATE_ZA(operand[0]);
        when PSTATEField_PM =>
            PSTATE.PM = operand[0];
    end;

</div>
