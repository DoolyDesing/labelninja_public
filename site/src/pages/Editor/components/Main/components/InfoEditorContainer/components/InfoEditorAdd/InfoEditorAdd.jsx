import styles from './InfoEdtiorAdd.module.scss'

// Иконки
import plus from '@assets/icons/plus_dark.svg'

export default function InfoEditorAdd({ onAdd }) {
	return (
		<button className={styles.InfoEditorAddContainer} onClick={onAdd}>
			<img src={plus} alt='+' />
			<h2>Добавить</h2>
		</button>
	)
}
