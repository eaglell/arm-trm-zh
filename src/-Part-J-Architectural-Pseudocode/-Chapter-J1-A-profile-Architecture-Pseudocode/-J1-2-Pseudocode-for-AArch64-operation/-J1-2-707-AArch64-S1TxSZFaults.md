##### ​J1.2.707 AArch64_S1TxSZFaults

##### J1.2.707 AArch64_S1TxSZFaults

<div>

    // AArch64_S1TxSZFaults()
    // ======================
    // Detect whether configuration of stage 1 TxSZ field generates a fault
    readonly func AArch64_S1TxSZFaults(regime : Regime, walkparams : S1TTWParams) => boolean
    begin
        let mintxsz : integer = AArch64_S1MinTxSZ(regime, walkparams);
        let maxtxsz : integer = AArch64_MaxTxSZ(walkparams.tgx);
        if UInt(walkparams.txsz) < mintxsz then
            if IsFeatureImplemented(FEAT_D128) then return TRUE; end;
            if IsFeatureImplemented(FEAT_LVA)  then return TRUE; end;
            return ImpDefBool(“Fault on TxSZ value below minimum”);
        end;
        if UInt(walkparams.txsz) > maxtxsz then
            return ImpDefBool(“Fault on TxSZ value above maximum”);
        end;
        return FALSE;
    end;

</div>
