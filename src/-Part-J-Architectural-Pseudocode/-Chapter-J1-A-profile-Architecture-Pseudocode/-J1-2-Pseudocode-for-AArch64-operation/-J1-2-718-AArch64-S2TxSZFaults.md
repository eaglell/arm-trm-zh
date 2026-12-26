##### ​J1.2.718 AArch64_S2TxSZFaults

##### J1.2.718 AArch64_S2TxSZFaults

<div>

    // AArch64_S2TxSZFaults()
    // ======================
    // Detect whether configuration of stage 2 TxSZ field generates a fault
    func AArch64_S2TxSZFaults(walkparams : S2TTWParams, s1aarch64 : boolean) => boolean
    begin
        let mintxsz : integer = AArch64_S2MinTxSZ(walkparams, s1aarch64);
        let maxtxsz : integer = AArch64_MaxTxSZ(walkparams.tgx);
        if UInt(walkparams.txsz) < mintxsz then
            if IsFeatureImplemented(FEAT_D128) then return TRUE; end;
            if IsFeatureImplemented(FEAT_LPA2) then return TRUE; end;
            if IsFeatureImplemented(FEAT_LPA)  then return TRUE; end;
            return ImpDefBool(“Fault on TxSZ value below minimum”);
        end;
        if UInt(walkparams.txsz) > maxtxsz then
            return ImpDefBool(“Fault on TxSZ value above maximum”);
        end;
        return FALSE;
    end;

</div>
