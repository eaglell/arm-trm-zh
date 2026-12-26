##### ​C5.9.1
GCSPOPCX, Guarded Control Stack Pop and Compare exception return
record

##### C5.9.1 GCSPOPCX, Guarded Control Stack Pop and Compare exception return record

The GCSPOPCX characteristics are:

Purpose  
Loads a GCS exception return record from the location indicated by the current GCS pointer register, compares the values loaded with the current ELR_ELx, SPSR_ELx, and LR, and increments the current GCS pointer register by the size of a GCS exception return record.

<!-- -->

Configuration  
This instruction is present only when FEAT_GCS is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to GCSPOPCX are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
GCSPOPCX is a 64-bit System instruction.

###### Field descriptions

This instruction has no applicable fields.

The value in the register specified by \<Xt\> is ignored.

###### Executing GCSPOPCX

Rt should be encoded as `'11111'`. If the Rt field is not set to `'11111'`, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction behaves as if the Rt field is set to `'11111'`.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `GCSPOPCX`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'000'` | `'0111'` | `'0111'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_GCS) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if IsFeatureImplemented(FEAT_GCS) && GCSEnabled(EL1) && GetCurrentEXLOCKEN() && !Halted() && PSTATE.EXLOCK == '1' then
            EXLOCKException();
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGITR_EL2().nGCSEPP == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif GCSEnabled(EL1) then
            GCSPOPCX();
        end;
    elsif PSTATE.EL == EL2 then
        if IsFeatureImplemented(FEAT_GCS) && GCSEnabled(EL2) && GetCurrentEXLOCKEN() && !Halted() && PSTATE.EXLOCK == '1' then
            EXLOCKException();
        elsif GCSEnabled(EL2) then
            GCSPOPCX();
        end;
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_GCS) && GCSEnabled(EL3) && GetCurrentEXLOCKEN() && !Halted() && PSTATE.EXLOCK == '1' then
            EXLOCKException();
        elsif GCSEnabled(EL3) then
            GCSPOPCX();
        end;
    end;
