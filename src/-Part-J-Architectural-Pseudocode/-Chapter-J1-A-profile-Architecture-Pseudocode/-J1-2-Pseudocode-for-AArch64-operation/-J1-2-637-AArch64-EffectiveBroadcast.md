##### ​J1.2.637
AArch64_EffectiveBroadcast

##### J1.2.637 AArch64_EffectiveBroadcast

<div>

    // AArch64_EffectiveBroadcast()
    // ============================
    func AArch64_EffectiveBroadcast(broadcast_in : Broadcast) => Broadcast
    begin
        var broadcast : Broadcast = broadcast_in;
        if PSTATE.EL != EL1 then return broadcast; end;
        if IsFeatureImplemented(FEAT_TLBID) then
            let fnb : bit = if IsHCRXEL2Enabled() then HCRX_EL2().FNB else ‘0’;
            case fnb::HCR_EL2().FB of
                when ‘00’ =>
                    pass;
                when ‘01’ =>
                    if broadcast == Broadcast_NSH then
                        // The operation is broadcast within the Inner Shareable shareability domain.
                        broadcast = Broadcast_ForcedISH;
                    end;
                when ‘10’ =>
                    if broadcast == Broadcast_ISH then
                        // The operation only affects the PE on which the instruction is executed.
                        broadcast = Broadcast_NSH;
                    end;
                when ‘11’ =>
                    if broadcast == Broadcast_ISH then
                        // The operation is broadcast to PEs which would share TLB entries with the
                        // current PE if CnP were 1.
                        broadcast = Broadcast_ISH_CnP;
                    end;
            end;
        else
            if broadcast == Broadcast_NSH && EL2Enabled() && HCR_EL2().FB == ‘1’ then
                broadcast = Broadcast_ForcedISH;
            end;
        end;
        return broadcast;
    end;

</div>
