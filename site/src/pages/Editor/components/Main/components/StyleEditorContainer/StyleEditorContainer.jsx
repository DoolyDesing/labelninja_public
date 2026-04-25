// Стили
import styles from './StyleEditorContainer.module.scss'

// Компоненты
import TextEditor from './components/TextEditor/TextEditor.jsx'

export default function StyleEditorContainer() {
	return (
		<div className={styles.StyleEditorContainer}>
			<TextEditor />
		</div>
	)
}
