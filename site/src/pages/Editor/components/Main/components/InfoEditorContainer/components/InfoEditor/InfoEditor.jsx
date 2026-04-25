// Иконки
import delete_icon from '@assets/icons/delete.svg'
import toucher_icon from '@assets/icons/toucher.svg'

import styles from './InfoEditor.module.scss'

export default function InfoEditor({
	id,
	value,
	onChange,
	onDelete,
	handleProps,
	setPreviewData,
}) {
	return (
		<>
			{/* Кнопка за которую тянут */}
			<div className={styles.InfoEditor}>
				<button type='button' className={styles.toucher} {...handleProps}>
					<img src={toucher_icon} alt='=' />
				</button>
				{/* Поле ввода текста */}
				<div className={styles.textContainer}>
					<input
						type='text'
						onChange={e => onChange(e.target.value)}
						id='InfoEditorText-{id}'
						placeholder='Введите текст'
					/>
				</div>
				<button
					className={styles.deleteContainer}
					type='button'
					onClick={onDelete}
				>
					<img src={delete_icon} alt='X' />
				</button>
			</div>
		</>
	)
}
