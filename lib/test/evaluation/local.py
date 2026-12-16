from lib.test.evaluation.environment import EnvSettings

def local_env_settings():
    settings = EnvSettings()

    # Set your local paths here.

    settings.davis_dir = ''
    settings.got10k_lmdb_path = '/home/haust/y/TCPTrack-main/data/got10k_lmdb'
    settings.got10k_path = '/home/haust/y/TCPTrack-main/data/got10k'
    settings.got_packed_results_path = ''
    settings.got_reports_path = ''
    settings.itb_path = '/home/haust/y/TCPTrack-main/data/itb'
    settings.lasot_extension_subset_path_path = '/home/haust/y/TCPTrack-main/data/lasot_extension_subset'
    settings.lasot_lmdb_path = '/home/haust/y/TCPTrack-main/data/lasot_lmdb'
    settings.lasot_path = '/home/haust/y/TCPTrack-main/data/lasot'
    settings.network_path = '/home/haust/y/TCPTrack-main/output/test/networks'    # Where tracking networks are stored.
    settings.nfs_path = '/home/haust/y/TCPTrack-main/data/nfs'
    settings.otb_path = '/home/haust/y/TCPTrack-main/data/otb'
    settings.prj_dir = '/home/haust/y/TCPTrack-main'
    settings.result_plot_path = '/home/haust/y/TCPTrack-main/output/test/result_plots'
    settings.results_path = '/home/haust/y/TCPTrack-main/output/test/tracking_results'    # Where to store tracking results
    settings.save_dir = '/home/haust/y/TCPTrack-main/output'
    settings.segmentation_path = '/home/haust/y/TCPTrack-main/output/test/segmentation_results'
    settings.tc128_path = '/home/haust/y/TCPTrack-main/data/TC128'
    settings.tn_packed_results_path = ''
    settings.tnl2k_path = '/home/haust/y/TCPTrack-main/data/tnl2k'
    settings.tpl_path = ''
    settings.trackingnet_path = '/home/haust/y/TCPTrack-main/data/trackingnet'
    # settings.uav_path = '/home/haust/y/TCPTrack-main/data/uav'
    settings.vot18_path = '/home/haust/y/TCPTrack-main/data/vot2018'
    settings.vot22_path = '/home/haust/y/TCPTrack-main/data/vot2022'
    settings.vot_path = '/home/haust/y/TCPTrack-main/data/VOT2019'
    settings.youtubevos_dir = ''

    settings.nat2021L_path = '/home/haust/y/data/NAT2021L'
    settings.darktrack2021_path = '/home/haust/y/data/DarkTrack2021'
    settings.nat2021_path = '/home/haust/y/data/NAT2021'
    settings.uavdark135_path = '/home/haust/y/data/UAVDark135_TSP_out'


    settings.dtb70_path = '/home/haust/y/data/DTB70'
    settings.latot_path = '/home/haust/y/data/LaTOT'
    settings.uavdt_path = '/home/haust/y/data/UAVDT'
    settings.uav_path = '/home/haust/y/data/UAV20L'



    settings.uav123_10fps_path = '/home/haust/y/data/Dataset_UAV123_10fps/UAV123_10fps'
    settings.uav123_path = '/home/haust/y/data/Dataset_UAV123/UAV123'
    settings.uavtrack_path = '/home/haust/y/data/UAVTrack112/V4RFlight112'

    return settings