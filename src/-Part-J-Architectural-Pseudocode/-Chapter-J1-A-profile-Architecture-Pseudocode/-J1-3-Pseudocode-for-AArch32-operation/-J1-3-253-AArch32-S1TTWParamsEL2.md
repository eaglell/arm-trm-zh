##### ​J1.3.253 AArch32_S1TTWParamsEL2

##### J1.3.253 AArch32_S1TTWParamsEL2

<div>

    // AArch32_S1TTWParamsEL2()
    // ========================
    // Gather stage 1 translation table walk parameters for EL2 regime
    func AArch32_S1TTWParamsEL2() => S1TTWParams
    begin
        var walkparams : S1TTWParams;
        walkparams.tgx  = TGx_4KB;
        walkparams.t0sz = HTCR().T0SZ;
        walkparams.irgn = HTCR().IRGN0;
        walkparams.orgn = HTCR().ORGN0;
        walkparams.sh   = HTCR().SH0;
        walkparams.hpd  = if IsFeatureImplemented(FEAT_AA32HPD) then HTCR().HPD else ‘0’;
        walkparams.ee   = HSCTLR().EE;
        walkparams.wxn  = HSCTLR().WXN;
        if IsFeatureImplemented(FEAT_LSMAOC) then
            walkparams.ntlsmd = HSCTLR().nTLSMD;
        else
            walkparams.ntlsmd = ‘1’;
        end;
        walkparams.mair = HMAIR1()::HMAIR0();
        return walkparams;
    end;

</div>
