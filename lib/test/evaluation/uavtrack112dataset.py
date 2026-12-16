
import os
import re
import numpy as np

from lib.test.evaluation.data import Sequence, BaseDataset, SequenceList


class UAVTrack112Dataset(BaseDataset):
    """UAVTrack112 dataset."""

    def __init__(self):
        super().__init__()

        self.base_path = self.env_settings.uavtrack_path

        self.anno_path = os.path.join(self.base_path, 'anno')

        if not os.path.isdir(self.anno_path):
            raise FileNotFoundError(
                f'UAVTrack112 标注目录不存在: {self.anno_path}'
            )

        self.sequence_list = self._get_sequence_list()

        # 自动搜索并匹配所有序列的图像
        self.sequence_images = self._get_all_image_paths()

    def get_sequence_list(self):
        return SequenceList([
            self._construct_sequence(s) for s in self.sequence_list
        ])

    @staticmethod
    def _natural_sort_key(path):
        """自然排序，保证 1.jpg, 2.jpg, 10.jpg 的顺序正确。"""
        filename = os.path.basename(path)
        return [
            int(text) if text.isdigit() else text.lower()
            for text in re.split(r'(\d+)', filename)
        ]

    def _get_all_image_paths(self):
        """递归搜索图像，并根据序列文件夹名称建立索引。"""

        image_extensions = (
            '.jpg', '.jpeg', '.png', '.bmp', '.tif', '.tiff'
        )

        sequence_set = set(self.sequence_list)

        image_dict = {
            sequence_name: [] for sequence_name in self.sequence_list
        }

        for root, dirs, files in os.walk(self.base_path):

            # 不搜索标注目录
            dirs[:] = [
                d for d in dirs if d.lower() != 'anno'
            ]

            relative_path = os.path.relpath(root, self.base_path)

            if relative_path == '.':
                continue

            path_parts = relative_path.split(os.sep)

            # 根据路径中的序列名称匹配
            matched_names = [
                part for part in path_parts
                if part in sequence_set
            ]

            if not matched_names:
                continue

            sequence_name = matched_names[-1]

            for filename in files:
                if filename.lower().endswith(image_extensions):
                    image_path = os.path.join(root, filename)
                    image_dict[sequence_name].append(image_path)

        # 自然排序
        for sequence_name in image_dict:
            image_dict[sequence_name].sort(
                key=self._natural_sort_key
            )

        return image_dict

    def _construct_sequence(self, sequence_name):

        anno_path = os.path.join(
            self.anno_path, sequence_name + '.txt'
        )

        # -----------------------------
        # 1. 读取 GT 标注
        # -----------------------------
        ground_truth_list = []

        with open(anno_path, 'r', encoding='utf-8-sig') as f:
            lines = f.readlines()

        for line_idx, line in enumerate(lines):

            line = line.strip()

            # 空行
            if not line:
                ground_truth_list.append(
                    [np.nan, np.nan, np.nan, np.nan]
                )
                continue

            # 兼容逗号和空格分隔
            if ',' in line:
                values = line.split(',')
            else:
                values = line.split()

            # 四个 NaN
            if len(values) == 4 and all(
                v.strip().lower() == 'nan' for v in values
            ):
                ground_truth_list.append(
                    [np.nan, np.nan, np.nan, np.nan]
                )
                continue

            # 单独一个 NaN
            if len(values) == 1 and values[0].strip().lower() == 'nan':
                ground_truth_list.append(
                    [np.nan, np.nan, np.nan, np.nan]
                )
                continue

            # 检查标注格式
            if len(values) != 4:
                raise ValueError(
                    f'UAVTrack112 标注格式错误！\n'
                    f'序列：{sequence_name}\n'
                    f'行号：{line_idx + 1}\n'
                    f'内容：{repr(line)}'
                )

            try:
                bbox = [float(v.strip()) for v in values]
            except ValueError:
                raise ValueError(
                    f'UAVTrack112 标注包含非数字内容！\n'
                    f'序列：{sequence_name}\n'
                    f'行号：{line_idx + 1}\n'
                    f'内容：{repr(line)}'
                )

            ground_truth_list.append(bbox)

        ground_truth_rect = np.asarray(
            ground_truth_list, dtype=np.float32
        ).reshape(-1, 4)

        # -----------------------------
        # 2. 获取对应序列的图像
        # -----------------------------
        frames_list = self.sequence_images.get(sequence_name, [])

        if len(frames_list) == 0:
            raise FileNotFoundError(
                f'UAVTrack112 没有找到序列图像！\n'
                f'序列：{sequence_name}\n'
                f'数据集根目录：{self.base_path}\n'
                f'请检查该序列的图像是否存放在数据集目录下。'
            )

        # -----------------------------
        # 3. 检查图像与标注数量
        # -----------------------------
        if len(frames_list) != len(ground_truth_rect):
            raise ValueError(
                f'UAVTrack112 图像与标注数量不一致！\n'
                f'序列：{sequence_name}\n'
                f'图像数量：{len(frames_list)}\n'
                f'标注数量：{len(ground_truth_rect)}'
            )

        print(
            f'{sequence_name}: '
            f'{len(frames_list)} frames loaded.'
        )

        return Sequence(
            sequence_name,
            frames_list,
            'uavtrack112',
            ground_truth_rect
        )

    def __len__(self):
        return len(self.sequence_list)

    def _get_sequence_list(self):

        seqs = os.listdir(self.anno_path)

        name_list = []

        for seqname in seqs:
            if seqname.endswith('.txt'):
                name_list.append(seqname[:-4])

        return sorted(name_list)
